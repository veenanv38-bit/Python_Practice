def is_palindrome(word):
    cleaned = word.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def main():
    for word in ["racecar", "RaceCar", "never odd or even", "hello"]:
        if is_palindrome(word):
            print(f"'{word}' is a palindrome")
        else:
            print(f"'{word}' is not a palindrome")


if __name__ == "__main__":
    main()