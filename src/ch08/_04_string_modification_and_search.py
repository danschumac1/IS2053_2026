# python ./src/ch8/_04_string_modification_and_search.py
# THIS SCRIPT INTRODUCES STRING MODIFICATION AND SEARCH METHODS


def main():
    raw_name = "   dAn sChUmAcHeR   "

    print("Original value:")
    print(repr(raw_name))

    print()

    # String methods return new strings.
    cleaned_name = raw_name.strip()
    lowercase_name = cleaned_name.lower()
    uppercase_name = cleaned_name.upper()
    title_name = cleaned_name.title()

    print("strip():", repr(cleaned_name))
    print("lower():", lowercase_name)
    print("upper():", uppercase_name)
    print("title():", title_name)

    print()

    sentence = "Python is fun because Python is readable."

    # in and not in test membership.
    print('"Python" in sentence:', "Python" in sentence)
    print('"Java" not in sentence:', "Java" not in sentence)

    print()

    # startswith() and endswith() return Boolean values.
    filename = "grades.csv"

    print("Starts with grades:", filename.startswith("grades"))
    print("Ends with .csv:", filename.endswith(".csv"))

    print()

    # find() returns the first index or -1.
    position = sentence.find("readable")

    print("Position of readable:", position)

    print()

    # replace() returns a modified copy.
    revised_sentence = sentence.replace("fun", "powerful")

    print("Original sentence:")
    print(sentence)

    print("Revised sentence:")
    print(revised_sentence)


if __name__ == "__main__":
    main()
