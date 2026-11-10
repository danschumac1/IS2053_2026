"""IS 2053 — Instructor demo: train a tiny bigram model, then generate text.

Run: python train_and_generate.py
Requires live_review.py and shakespeare.txt in the same folder.
No external libraries. This is NOT a neural network or modern LLM.

python ./src/T2Review/train_and_generate.py

"""

import random

# Import the SAME Tokenizer students built in the live lesson.
# Thanks to if __name__ == "__main__", importing does not run that lesson.
from live_review import Tokenizer


# 1 — TRAIN THE MODEL BY COUNTING WHICH TOKEN FOLLOWS WHICH
# A bigram model looks at only ONE previous token.
# transitions[current_id][next_id] = how many times this pair appeared.
def train_bigram(token_ids: list[int]) -> dict[int, dict[int, int]]:
    transitions: dict[int, dict[int, int]] = {}

    for position in range(len(token_ids) - 1):
        current_id: int = token_ids[position]
        next_id: int = token_ids[position + 1]

        if current_id not in transitions:
            transitions[current_id] = {}

        next_counts: dict[int, int] = transitions[current_id]
        next_counts[next_id] = next_counts.get(next_id, 0) + 1

    return transitions


# 2 — GENERATE BY SAMPLING THE NEXT WORD FROM THE LEARNED COUNTS
# More frequent next words get selected more often, but not always.
def generate(
    tokenizer: Tokenizer,
    transitions: dict[int, dict[int, int]],
    start_word: str,
    number_of_new_words: int = 30,
) -> str:
    # encode() returns a list, so [0] extracts the first token's ID.
    start_ids: list[int] = tokenizer.encode(start_word)
    if len(start_ids) != 1:
        raise ValueError("start_word must contain exactly one word")

    generated: list[int] = [start_ids[0]]

    for _ in range(number_of_new_words):
        current_id: int = generated[-1]
        if current_id not in transitions:
            break  # Nothing ever followed this token in the text.

        next_counts: dict[int, int] = transitions[current_id]
        options: list[int] = list(next_counts.keys())
        weights: list[int] = list(next_counts.values())
        next_id: int = random.choices(options, weights=weights, k=1)[0]
        generated.append(next_id)

    return tokenizer.decode(generated)


# 3 — CONNECT TRAINING AND GENERATION
# You can pass a DIFFERENT text filename when calling main().
def main(input_file: str = "shakespeare.txt") -> None:
    tokenizer: Tokenizer = Tokenizer(input_file)
    tokens: list[str] = tokenizer.tokenize(tokenizer.text)
    tokenizer.build_vocab(tokens)
    token_ids: list[int] = tokenizer.encode(tokenizer.text)

    transitions: dict[int, dict[int, int]] = train_bigram(token_ids)
    print("TRAINING COMPLETE")
    print("Total training tokens:", len(token_ids))
    print("Vocabulary size:", len(tokenizer.word_to_idx))

    # Inspect the tokens that follow a common word in the file.
    start_word: str = "the" if "the" in tokenizer.word_to_idx else tokens[0]
    start_idx: int = tokenizer.word_to_idx[start_word]
    print(f"\nMOST COMMON WORDS AFTER '{start_word}':")
    next_counts: dict[int, int] = transitions.get(start_idx, {})
    for next_idx, count in sorted(next_counts.items(), key=lambda item: item[1], reverse=True)[:10]:
        print(f"  {tokenizer.idx_to_word[next_idx]}: {count}")

    random.seed(42)  # Repeatable results for a classroom demonstration.
    print("\nGENERATED TEXT 1:")
    print(generate(tokenizer, transitions, start_word, 40))
    print("\nGENERATED TEXT 2:")
    print(generate(tokenizer, transitions, start_word, 40))


# 4 — MAIN IDIOM: THE DEMO ONLY RUNS IF THIS FILE IS EXECUTED
if __name__ == "__main__":
    main()

# DISCUSSION:
# - "Training" here means counting word pairs, not optimizing neural weights.
# - Why does a one-word context often generate nonsense?
# - Why do different random samples produce different outputs?
# - Modern LLMs have learned representations and a much larger context window.
