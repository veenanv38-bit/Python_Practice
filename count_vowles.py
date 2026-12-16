def count_vowels(sentence):
    count_vowels=0
    for i in sentence:
        if i in ('a','e','i','o','u'):
            count_vowels=count_vowels+1
    return count_vowels

    main(sentence="we are the world")
def main(sentence):
   
    no_of_vowels=count_vowels(sentence)
    print("the no of vowels in "+sentence +f" is {no_of_vowels}")

if __name__ == "__main__":
    main("we are the world")
    main("Where there is a will, there is a way")