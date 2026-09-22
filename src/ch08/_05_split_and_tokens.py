# python ./src/ch8/_05_split_and_tokens.py
# THIS SCRIPT INTRODUCES split(), TOKENS, AND DELIMITERS


def display_tokens(data, delimiter):
    """Split a string and display each token."""
    tokens = data.split(delimiter)

    for token_number in range(len(tokens)):
        print(f"Token {token_number + 1}: {tokens[token_number]}")


def main():
    sentence = "one two three four"

    print("Splitting on spaces:")
    display_tokens(sentence, " ")

    print()

    date_string = "11/26/2026"

    print("Splitting a date:")
    display_tokens(date_string, "/")

    print()

    score_data = "87,79,91,82,94"

    print("Splitting CSV-style data:")
    score_tokens = score_data.split(",")

    total = 0

    for token in score_tokens:
        score = int(token)
        total += score

    average = total / len(score_tokens)

    print("Scores:", score_tokens)
    print(f"Average: {average:.1f}")


if __name__ == "__main__":
    main()
