#!/usr/bin/env python
# coding: utf-8

import os
import json
import pickle
import numpy as np
import ast
from pathlib import Path
from typing import List, Dict, Any, Tuple
import faiss
from sentence_transformers import SentenceTransformer
from rank_bm25 import BM25Okapi
import re
from openai import OpenAI
from dotenv import load_dotenv


# In[3]:


INDEXES_DIR = "indexes"
SIMILARITY_THRESHOLD = 0.70 # above this threshold, two code snippets are considered plagiats, below it not plagiat
K_RETRIEVE = 6 # top k for retrieval
K_RAG = 5 # top 5 to give to RAG
load_dotenv('.env')
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None


# In[4]:


# loading indexes

with open(f"{INDEXES_DIR}/config.json") as f:
    config = json.load(f)

with open(f"{INDEXES_DIR}/chunks.pkl", "rb") as f:
    chunks = pickle.load(f)

embeddings = np.load(f"{INDEXES_DIR}/embeddings.npy")

faiss_index = faiss.read_index(f"{INDEXES_DIR}/faiss.bin")

with open(f"{INDEXES_DIR}/bm25.pkl", "rb") as f:
    bm25_index = pickle.load(f)

with open(f"{INDEXES_DIR}/tokens.pkl", "rb") as f:
    tokenized_corpus = pickle.load(f)

embedding_model = SentenceTransformer(config["model"])


# In[5]:


def tokenize_code(code: str):
    return re.findall(r"[A-Za-z_][A-Za-z0-9_]*", code)
# already defined in indexing for bm25 but does not work when imported


# In[ ]:


# 1. pure embedding search

def detect_embedding(test_code: str, k=K_RETRIEVE):
    test_embedding = embedding_model.encode(
        [test_code],
        normalize_embeddings=True, # since initially we also normalized corpus embeddings. we need to compute cosine similarity
        convert_to_numpy=True
    )

    sims, idxs = faiss_index.search(test_embedding.astype("float32"), k)

    matches = []
    for rank, (i, score) in enumerate(zip(idxs[0], sims[0]), 1):
        matches.append({
            "rank": rank,
            "chunk_id": int(i),
            "similarity": float(score),
            "file": chunks[i]["source_file"],
            "func": chunks[i]["function_name"]
        })

    return {
        "method": "embedding",
        "predicted": bool(sims[0][0] >= SIMILARITY_THRESHOLD),
        "confidence": float(sims[0][0]),
        "matches": matches
    }




# In[ ]:


# 2. direct llm

def detect_llm_full(test_code: str, max_chars=100000):

    if not client:
        return {
            "method": "direct_llm",
            "error": "Missing API key"
        }

    corpus = ""
    char_count = 0

    for i, ch in enumerate(chunks):
        # appends chunks to the corpus to then pass to llm call. 
        block = f"\n### CHUNK {i+1}\n{ch['text']}\n"
        if char_count + len(block) > max_chars:
            corpus += f"\n[Corpus truncated after {i+1} chunks]\n"
            break
        corpus += block
        char_count += len(block)


    prompt = f""" You are an expert code plagiarism analyst. REFERENCE CORPUS: {corpus} TEST CODE: {test_code}
      Determine: - Is this plagiarized? - Why? -  Confidence(how confident you are) from zero to 1, Respond as JSON:
      {{ "plagiarized": true/false, "confidence": number, "reason": "short" }} """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=0,
            messages=[
                {
                    "role": "system",
                    "content": "You are a professional plagiarism detector. Given reference corpus and test code, determine whether test code is plagiarised."
                },
                {"role": "user", "content": prompt}
            ]
        )

        txt = response.choices[0].message.content
        return {
            "method": "direct_llm",
            "response_raw": txt
        }

    except Exception as e:
        # catching any llm or netowek error. i run it so many times, i hope my money will be enough for you to also run it
        return {
            "method": "direct_llm",
            "error": str(e),
            "partial_corpus_size": char_count
        }



# In[ ]:


#  3. standard RAG

def detect_rag(test_code: str, k=K_RAG):

    test_embedding = embedding_model.encode(
        [test_code],
        normalize_embeddings=True,
        convert_to_numpy=True
    )

    sims, idxs = faiss_index.search(test_embedding.astype("float32"), k)

    retrieved = []
    context = ""

    for rank, (i, score) in enumerate(zip(idxs[0], sims[0]), 1):
        ch = chunks[i]
        retrieved.append({
            "rank": rank,
            "chunk_id": int(i),
            "similarity": float(score),
            "file": ch["source_file"],
            "func": ch["function_name"]
        })
        context += f"\n# Match {rank} (sim={score:.3f})\n{ch['text']}\n\n"

    prompt = f""" You are an expert code plagiarism analyst. REFERENCE CORPUS: {context} TEST CODE: {test_code}
      Determine: - Is this plagiarized? - Why? - Confidence(how confident you are) from zero to 1, Respond as JSON:
      {{ "plagiarized": true/false, "confidence": number, "reason": "short" }} """

    try:

       response = client.chat.completions.create(
       model="gpt-4o-mini",
       temperature=0,
       messages=[
                {"role": "system", "content": "You detect plagiarism."},
                {"role": "user", "content": prompt}
            ]
        )

       txt = response.choices[0].message.content.upper()

       return {
            "method": "rag",
            "llm_raw": txt,
            "retrieved": retrieved
        }

    except Exception as e:

        return {
            "method": "rag",
            "error": str(e),
        }




# In[ ]:


# hybrid RAG

def detect_hybrid(test_code: str, k=K_RAG, kr=K_RETRIEVE):

    # Dense retrieval - which code is semantically most similar
    emb = embedding_model.encode(
        [test_code],
        normalize_embeddings=True,
        convert_to_numpy=True
    )
    sims, idxs = faiss_index.search(emb.astype("float32"), kr)
    dense = [(int(i), float(score)) for i, score in zip(idxs[0], sims[0])]

    # Sparse - lexical matches
    tok = tokenize_code(test_code)
    scores = bm25_index.get_scores(tok)
    sparse_ids = np.argsort(scores)[::-1][:kr]
    sparse = [(int(i), float(scores[i])) for i in sparse_ids]

    # Fusion - top results from either BM25 or FAISS get more weight
    fusion = {}
    for r, (idx, _) in enumerate(dense, 1):
        fusion[idx] = fusion.get(idx, 0) + 1/(60+r)
    for r, (idx, _) in enumerate(sparse, 1):
        fusion[idx] = fusion.get(idx, 0) + 1/(60+r)

    best = sorted(fusion.items(), key=lambda x: x[1], reverse=True)[:k] # top k items are chosen by combined score

    context = ""
    meta = []
    for rank, (i, score) in enumerate(best, 1):
        ch = chunks[i]
        meta.append({
            "rank": rank,
            "chunk_id": i,
            "fusion": score,
            "file": ch["source_file"],
            "func": ch["function_name"]
        })
        context += f"\n## Match {rank} fusion={score:.3f}\n{ch['text']}\n"

    prompt = f""" You are an expert code plagiarism analyst. REFERENCE CORPUS: {context} TEST CODE: {test_code}
      Determine: - Is this plagiarized? - Why? - Confidence(how confident you are) from zero to 1, Respond as JSON:
      {{ "plagiarized": true/false, "confidence": number, "reason": "short" }} """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=0,
            messages=[
                {"role": "system", "content": "You detect plagiarism"},
                {"role": "user", "content": prompt}
            ]
        )

        txt = response.choices[0].message.content.upper()

        return {
            "method": "hybrid",
            "fusion_meta": meta,
            "llm_raw": txt
        }

    except Exception as e:
        return {
            "method": "hybrid",
            "error": str(e)
        }
