def DisplayGrade(no):

    if no >= 75:
        return "Distinction"
    elif no >= 60:
        return "First Class"
    elif no >= 50:
        return "Second Class"
    else:
        return "Fail"


def main():

    A = int(input("Enter Marks: "))

    Result = DisplayGrade(A)

    print("Grade:", Result)


if __name__ == "__main__":
    main()