# python ./src/ch7/pt2/_05_tuples.py
# THIS SCRIPT INTRODUCES TUPLES


def display_tournament_summary(game_info, player_names, score_table):
    """Display the final tournament summary."""
    game_name, number_of_rounds = game_info

    print(game_name)
    print(f"Number of rounds: {number_of_rounds}")
    print()

    for index in range(len(player_names)):
        total_score = sum(score_table[index])
        average_score = total_score / len(score_table[index])

        print(
            f"{player_names[index]}: "
            f"{score_table[index]} | "
            f"Average: {average_score:.1f}"
        )


def main():
    # A tuple is useful for data that should not change.
    game_info = ("Python Points Tournament", 3)

    player_names = ["Avery", "Camilla", "Jon"]

    score_table = [
        [72, 88, 91],
        [95, 83, 89],
        [64, 70, 76],
    ]

    display_tournament_summary(
        game_info,
        player_names,
        score_table,
    )

    print()

    # Tuple elements can be read using indexes.
    print("Tournament name:", game_info[0])
    print("Rounds:", game_info[1])

    print()

    # Tuples support min(), max(), sum(), slicing, and loops.
    round_one_scores = (
        score_table[0][0],
        score_table[1][0],
        score_table[2][0],
    )

    print("Round-one scores:", round_one_scores)
    print("Lowest:", min(round_one_scores))
    print("Highest:", max(round_one_scores))
    print("Total:", sum(round_one_scores))

    print()

    # This would cause an error because tuples are immutable:
    # game_info[1] = 4

    # Lists and tuples can be converted into one another.
    editable_game_info = list(game_info)
    editable_game_info[1] = 4

    updated_game_info = tuple(editable_game_info)
    print("Updated tuple:", updated_game_info)


if __name__ == "__main__":
    main()
