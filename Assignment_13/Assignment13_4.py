def BinaryEquivalent(no):

    binary = ""

    if no == 0:
        binary = "0"
    else:
        while no > 0:
            rem = no % 2
            binary = str(rem) + binary
            no = no // 2

    return binary


def main():

    A = int(input("Enter a Number: "))

    Result = BinaryEquivalent(A)

    print("Binary equivalent:", Result)


if __name__ == "__main__":
    main()