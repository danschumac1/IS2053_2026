# python ./src/ch8/_06_login_name_generator.py
# THIS SCRIPT BUILDS A LOGIN NAME USING STRING OPERATIONS


def create_login_name(first_name, last_name, student_id):
    """Create a login name from pieces of three strings."""
    first_part = first_name[:3]
    last_part = last_name[:3]
    id_part = student_id[-3:]

    login_name = first_part + last_part + id_part

    return login_name.lower()


def main():
    first_name = input("Enter your first name: ").strip()
    last_name = input("Enter your last name: ").strip()
    student_id = input("Enter your student ID: ").strip()

    login_name = create_login_name(
        first_name,
        last_name,
        student_id,
    )

    print(f"Your login name is: {login_name}")


if __name__ == "__main__":
    main()
