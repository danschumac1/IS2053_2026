# python ./src/ch7/pt2/_00_list_methods_and_functions.py
# THIS SCRIPT REVIEWS COMMON LIST METHODS AND FUNCTIONS


def main():
    # Start with a list of player scores.
    scores = [72, 88, 91]
    print("Starting scores:", scores)

    print()

    # append() adds an element to the end of a list.
    scores.append(84)
    print("After append(84):", scores)

    # insert() adds an element at a specific index.
    scores.insert(1, 95)
    print("After insert(1, 95):", scores)

    print()

    # remove() deletes the first matching value.
    scores.append(88)
    print("Before remove(88):", scores)

    scores.remove(88)
    print("After remove(88):", scores)

    # del removes an element using its index.
    del scores[2]
    print("After del scores[2]:", scores)

    print()

    # sort() changes the original list.
    scores.sort()
    print("After sort():", scores)

    print()

    # min(), max(), and sum() are built-in functions.
    lowest_score = min(scores)
    highest_score = max(scores)
    total_points = sum(scores)

    print(f"Lowest score: {lowest_score}")
    print(f"Highest score: {highest_score}")
    print(f"Total points: {total_points}")


if __name__ == "__main__":
    main()
