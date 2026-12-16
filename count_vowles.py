def count_vowels(sentence):
    count=0
    for i in sentence:
        if i.lower() in ('a','e','i','o','u'):
            count=count+1
    return count

def main(sentence):
    no_of_vowels=count_vowels(sentence)
    print("the no of vowels in "+sentence +f" is {no_of_vowels}")

if __name__ == "__main__":
    main("we are the world")
    main("Where there is a will, there is a way")