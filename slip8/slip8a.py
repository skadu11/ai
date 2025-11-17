def count_case(string):
    upper_count = 0
    lower_count = 0

    for char in string:
        if char.isupper():
            upper_count += 1
        elif char.islower():
            lower_count += 1

    return upper_count, lower_count

def main():
    # Accept a string from the user
    user_input = input("Enter a string: ")

    # Count uppercase and lowercase letters
    upper_count, lower_count = count_case(user_input)

    # Print the results
    print(f"Number of uppercase letters: {upper_count}")
    print(f"Number of lowercase letters: {lower_count}")

if __name__ == "__main__":
    main()

