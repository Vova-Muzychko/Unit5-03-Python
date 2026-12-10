#!/usr/bin/env python3

# Created by: Vova M
# Created on: December 10, 2026
# This program takes an Ontario rubric level and returns the middle percentage.


def calc_mark(level):
    # This function converts a level string into a middle percentage mark
    if level == "4+":
        mark = 97
    elif level == "4":
        mark = 90
    elif level == "4-":
        mark = 83
    elif level == "3+":
        mark = 78
    elif level == "3":
        mark = 75
    elif level == "3-":
        mark = 71
    elif level == "2+":
        mark = 68
    elif level == "2":
        mark = 65
    elif level == "2-":
        mark = 61
    elif level == "1+":
        mark = 58
    elif level == "1":
        mark = 55
    elif level == "1-":
        mark = 51
    elif level == "R":
        mark = 25
    else:
        mark = -1

    # Single return statement at the very end
    return mark


def main():
    # Get the level from the user
    level_from_user = input("Enter the level you want converted to a percentage: ")

    # Call the function
    calculated_mark = calc_mark(level_from_user)

    # Display the result or an error message
    if calculated_mark == -1:
        print("Invalid level entered.")
    else:
        print(
            "Level {0} has a middle percentage of {1}%.".format(
                level_from_user, calculated_mark
            )
        )

    print("\nDone.")


if __name__ == "__main__":
    main()
