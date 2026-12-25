def CheckVowel(Ch):

    if Ch in ('A','E','I','O','U','a','e','i','o','u'):
        print("Vowel")
    else:
        print("Consonant")

def main():
    cNo = input("enter a character:")

    CheckVowel(cNo)

if __name__ == "__main__":
    main()