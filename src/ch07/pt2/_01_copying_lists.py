# python ./src/ch7/pt2/_01_copying_lists.py
# THIS SCRIPT COMPARES ALIASING AND COPYING


def main():
    original_scores = [72, 88, 91]

    # This does NOT create a new list.
    # Both variables refer to the same list.
    alias_scores = original_scores

    alias_scores.append(100)

    print("After changing alias_scores:")
    print("original_scores:", original_scores)
    print("alias_scores:   ", alias_scores)

    print()

    # The copy() method creates a separate list.
    copied_scores = original_scores.copy()

    copied_scores.append(65)

    print("After changing copied_scores:")
    print("original_scores:", original_scores)
    print("copied_scores:  ", copied_scores)

    print()

    # A full slice also creates a shallow copy.
    backup_scores = original_scores[:]

    del backup_scores[0]

    print("After changing backup_scores:")
    print("original_scores:", original_scores)
    print("backup_scores:  ", backup_scores)


if __name__ == "__main__":
    main()
