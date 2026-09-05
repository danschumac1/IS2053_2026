# python ./src/ch9/_07_pickle_dictionary_storage.py
# THIS SCRIPT SAVES AND LOADS DICTIONARIES USING PICKLE


import pickle


DATA_FILENAME = "gradebook.dat"


def save_gradebook(gradebook, filename):
    """Serialize and save a dictionary to a binary file."""
    with open(filename, "wb") as gradebook_file:
        pickle.dump(gradebook, gradebook_file)


def load_gradebook(filename):
    """Load and return a pickled dictionary."""
    try:
        with open(filename, "rb") as gradebook_file:
            return pickle.load(gradebook_file)

    except FileNotFoundError:
        print("No saved gradebook was found.")
        return {}

    except EOFError:
        print("The gradebook file is empty or incomplete.")
        return {}

    except pickle.UnpicklingError:
        print("The gradebook file could not be unpickled.")
        return {}


def display_gradebook(gradebook):
    """Display each student and their average score."""
    if not gradebook:
        print("The gradebook is empty.")
        return

    for student, scores in gradebook.items():
        average = sum(scores) / len(scores)

        print(
            f"{student}: "
            f"{scores} | "
            f"Average: {average:.1f}"
        )


def main():
    gradebook = {
        "Ana": [92, 88, 95],
        "Ben": [84, 79, 90],
        "Carlos": [88, 91, 86],
    }

    save_gradebook(gradebook, DATA_FILENAME)
    print(f"Gradebook pickled and saved to {DATA_FILENAME}.")

    print()

    loaded_gradebook = load_gradebook(DATA_FILENAME)

    print("Unpickled gradebook:")
    display_gradebook(loaded_gradebook)


if __name__ == "__main__":
    main()
