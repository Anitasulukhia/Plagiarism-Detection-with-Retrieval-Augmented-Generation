import random

def count_vowels(text):
    vowels = 'aeiouAEIOU'
    return sum(1 for char in text if char in vowels)

def main():
    print("Random Vowel Counter!")
    words = [
        "artificial", "intelligence", "python", "programming", "complexity",
        "solution", "factorial", "generator", "iteration", "recursive"
    ]
    word = random.choice(words)
    print(f"Selected word: {word}")
    v_count = count_vowels(word)
    print(f"Number of vowels in '{word}': {v_count}")

if __name__ == "__main__":
    main()