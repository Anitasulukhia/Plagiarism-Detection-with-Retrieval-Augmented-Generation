**Project Overview**

This repository contains code and notebooks for experimenting with code-plagiarism detection using multiple retrieval and
reasoning strategies (embedding search, BM25, FAISS, and RAG variants). The workflow includes generating synthetic data,
indexing (chunking + embeddings), and running different detectors implemented in interactive ipynb.

**Repository Layout**
- `data/`: input datasets and generated examples
	- `reference_corpus/`: original reference Python files
	- `plagiarism/`: rewritten/plagiarised variants
	- `non_plagiats/`: generated non-plagiarised examples
	- `test.json`: dataset metadata used by experiments
- `indexes/`: index artifacts (`config.json`, `embeddings.npy`, FAISS index, BM25 pickle)
- `results/`: output results (e.g. `file_results.json`)
- `functions.py`: main helper functions (index loading, detectors like `detect_hybrid`, RAG functions, etc.)
- `generate_data.ipynb`: notebook to generate synthetic data and plagiarised variants
- `indexing.ipynb`: notebook to build indexes and chunking strategies
- `*.ipynb`: other interactive experiments

**Prerequisites**
- Python 3.9+ (recommended)
- A working virtual environment and the dependencies in `requirements.txt`

Create and activate a venv, then install dependencies:

**Environment variables**

Create a `.env` file in the repository root containing your OpenAI key (used by the notebooks and `functions.py`):

```text
OPENAI_API_KEY=sk-....
```

**How to run the notebooks**

- To generate synthetic data and the `data/test.json` dataset, open and run `generate_data.ipynb` in Jupyter Notebook/Lab. This notebook calls the OpenAI API to produce plagiarism-like variants and non-plagiarised examples.

- To create embeddings, chunk the corpus, and write index artifacts into `indexes/`, open and run `indexing.ipynb`.

note that functions.py is just created as a copy py file of interactive ipynb notebook, since functions can not be implemented from ipynb. 
evaluation uses this py file to import functions

**Where outputs are written**
- Results from evaluation runs are saved to `results/` (for example `results/file_results.json`).

**Recommended workflow**
1. Install dependencies and set `OPENAI_API_KEY` in `.env`.
2. Run `generate_data.ipynb` to populate `data/` (only needed if you want regenerated examples).
3. Run `indexing.ipynb` to create `indexes/` (embeddings, FAISS, BM25 pickles).
4. run 'interactive.ipynb' to initialize functions to be later used in evaluation
5. finally run 'evaluation.ipyn' to populate outputs to result and generate png comparison image

 **Experiments**

During development, I tried different parameters and approaches to see what worked best.
One of the first things I experimented with was how to split the code before embedding it. 

I tested two strategies: chunking by whole file and chunking by individual function. 
File-level chunking treats the entire source file as one block, and at first it seemed efficient because most files were small, 
so it produced fewer embeddings and made comparisons faster. But this approach later showed its weakness. 
When everything in the file is embedded together, the model sees comments, helper functions, imports, and unrelated logic all mixed in. 
This makes the embedding too general, and it becomes harder to detect the specific part that was plagiarized.
Because of this, function-level chunking worked much better. Using Python’s AST, I extracted each function separately. 
Each chunk then represented a single piece of logic instead of the entire file. 
The embeddings were more focused and meaningful, and the detection improved because plagiarism usually occurs at the function level, 
not across a full project.


I also experimented with how many retrieved snippets to pass into the RAG system, as well as how much weight to give to dense vs sparse 
retrieval in the hybrid method. When I used small retrieval windows, the model was fast and the prompts stayed short, but sometimes it 
missed the correct match, which lowered recall. When I increased retrieval size, the system was more likely to find the original source, 
but it also brought in irrelevant context and increased the token cost, which reduced precision. Adjusting the fusion balance had similar 
effects. Dense-heavy settings worked better when the plagiarized code was rewritten but still structurally similar, while sparse-heavy 
settings were better when the code was copied almost directly. The most consistent results came from a balanced setup, because it caught 
both styles of plagiarism.
In the end, there was no single perfect setting. Each approach involved a trade-off between accuracy, speed, context size, and cost. 
For real-world use, a hybrid method with moderate parameters gave the best balance without being too expensive or too slow.

also tried different retrieval settings in the RAG and hybrid systems. Changing how many snippets the model retrieves had a clear effect.
With smaller retrieval windows, the system stayed fast and the prompts were short, but it sometimes failed to surface the relevant reference code. 
Increasing the retrieval window made it more likely to find the correct match, but it also increased token usage, which reduced 
overall reliability. Adjusting the balance between dense and sparse retrieval in the hybrid method produced similar behavior. 
Dense-focused settings worked better when the code had been rewritten or refactored, while sparse-focused settings were stronger for 
near-copy cases. The most stable results came from a balanced configuration, which handled both situations reasonably well. 

i also experimented with different SIMILARITY_THRESHOLD = 0.70, above which two code snippets are considered plagiarised. 0.7 works best based
on the confidence points different approaches, these 4 functions produce

Overall, there was no perfect setup. each choice traded off accuracy, speed, context size, and cost. you always have to give in something to gain
something else. so, in the end, i chose everyhting to be something in the middle

(my implementation works 100%, i guess because examples taken - leetcode questions are simpler then what people usually copy, so if 
i changed the reference corpus to something more complex, with multiple classes ... it would definetly drop)
-- I wrote this earlier because i am stupid and i was embedding with actual code + title. title included directory - plagiat or not. so chunks
and embeddings also included information about that. it was dumb and i fixed it. it works normally now i would say.