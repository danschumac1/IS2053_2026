"""IS 2053 — Chapters 6–10 review: a word-level Shakespeare tokenizer.

TYPE THE SECTIONS IN ORDER (# 1, # 2, ...).
Run: python ./src/T2Review/live_review.py
Place shakespeare.txt in the same folder, or pass a different filename to main().
"""


# 1 — CHAPTER 10: START WITH A CLASS
# A class groups related DATA (the vocabulary) and METHODS (the actions).
class Tokenizer:
    # 2 — CHAPTERS 6 AND 10: INITIALIZE THE OBJECT AND READ A FILE
    def __init__(self, input_file: str) -> None:
        # self means "this particular Tokenizer object".
        # Save the filename so our object remembers where its text came from.
        self.input_file: str = input_file

        # 'with open' closes the file for us, even if an error occurs.
        # .read() loads the entire file as ONE string.
        with open(self.input_file, "r", encoding="utf-8") as file:
            self.text: str = file.read()

        # These will be filled in when we build the vocabulary.
        # WORD -> INTEGER ID, e.g. {"the": 0, "king": 1}
        self.word_to_idx: dict[str, int] = {}
        # INTEGER ID -> WORD, e.g. {0: "the", 1: "king"}
        self.idx_to_word: dict[int, str] = {}
        # WORD -> NUMBER OF OCCURRENCES
        self.word_counts: dict[str, int] = {}

    # 3 — CHAPTERS 7 AND 8: CLEAN STRINGS AND MAKE A LIST OF WORDS
    def tokenize(self, text: str) -> list[str]:
        # Lowercase so "The" and "the" count as the same word.
        text = text.lower()

        # Replace common punctuation with spaces.
        # This is intentionally SIMPLE: not a modern LLM tokenizer!
        # Apostrophes and hyphens split words, e.g. "don't" -> "don", "t".
        for punctuation in ".,!?;:\"'()-":
            text = text.replace(punctuation, " ")

        # .split() creates a LIST of word strings, removing whitespace.
        return text.split()

    # 4 — CHAPTER 9: COUNT THE WORDS WITH A DICTIONARY
    def count_words(self, tokens: list[str]) -> dict[str, int]:
        self.word_counts = {}

        for word in tokens:
            # .get(word, 0): use the existing count or start at zero.
            self.word_counts[word] = self.word_counts.get(word, 0) + 1

        return self.word_counts

    # 5 — CHAPTER 9: MAKE TWO DICTIONARIES FOR THE VOCABULARY
    def build_vocab(self, tokens: list[str]) -> None:
        # Reset mappings in case we build a new vocabulary later.
        self.word_to_idx = {}
        self.idx_to_word = {}

        for word in tokens:
            # Give each UNIQUE word exactly one integer index.
            if word not in self.word_to_idx:
                idx: int = len(self.word_to_idx)  # 0, 1, 2, ...
                self.word_to_idx[word] = idx
                self.idx_to_word[idx] = word

    # 6 — CHAPTERS 7 AND 9: ENCODE WORDS AS INTEGERS
    def encode(self, text: str) -> list[int]:
        ids: list[int] = []
        for word in self.tokenize(text):
            # A new/unseen word raises KeyError. Discuss this with students!
            ids.append(self.word_to_idx[word])
        return ids

    # 7 — CHAPTERS 7–9: DECODE INTEGERS BACK INTO WORDS
    def decode(self, ids: list[int]) -> str:
        words: list[str] = []
        for idx in ids:
            words.append(self.idx_to_word[idx])

        # .join() turns our list back into a single string.
        return " ".join(words)

    # 8 — CHAPTER 6: WRITE THE VOCABULARY TO A FILE
    def save_vocab(self, output_file: str) -> None:
        with open(output_file, "w", encoding="utf-8") as file:
            for word, idx in self.word_to_idx.items():
                file.write(f"{word},{idx}\n")


# 9 — BRING THE WHOLE PROGRAM TOGETHER
# input_file is a PARAMETER; the default is our Shakespeare text.
def main(input_file: str = "shakespeare.txt") -> None:
    tokenizer: Tokenizer = Tokenizer(input_file)

    print("ORIGINAL TEXT (FIRST 150 CHARACTERS):")
    print(tokenizer.text[:150])  # List/string slicing review!

    tokens: list[str] = tokenizer.tokenize(tokenizer.text)
    print("\nFIRST 15 TOKENS:", tokens[:15])
    print("NUMBER OF TOKENS:", len(tokens))

    counts: dict[str, int] = tokenizer.count_words(tokens)
    print("COUNT OF 'the':", counts.get("the", 0))

    tokenizer.build_vocab(tokens)
    print("VOCABULARY SIZE:", len(tokenizer.word_to_idx))
    print("FIRST 10 VOCABULARY ENTRIES:", list(tokenizer.word_to_idx.items())[:10])

    # Use words from the loaded file so this example works for any corpus.
    example: str = " ".join(tokens[:8])
    ids: list[int] = tokenizer.encode(example)
    print("\nEXAMPLE:", example)
    print("ENCODED:", ids)
    print("DECODED:", tokenizer.decode(ids))

    tokenizer.save_vocab("vocab.txt")
    print("\nSaved vocabulary to vocab.txt")


# 10 — THE PYTHON MAIN IDIOM
# This runs main() if we run THIS file directly.
# It does NOT run main() when another file imports Tokenizer.
if __name__ == "__main__":
    main()

# QUESTIONS FOR STUDENTS:
# - Why do we want TWO dictionaries (word_to_idx and idx_to_word)?
# - What type does tokenize() return? What does encode() return?
# - Why is "The" normalized to "the"?
# - What happens when we encode a word that isn't in shakespeare.txt?
# - What happens to punctuation and capitalization when decoding?
