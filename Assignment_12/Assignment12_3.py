def Arithematic_Operation(no1,no2):
    return (no1+no2),(no1-no2),(no1*no2),(no1/2)

def main():
    iNo1 = int(input("Enter first Number:"))
    iNo2 = int(input("Enter second number :"))

    A,B,C,D = Arithematic_Operation(iNo1,iNo2)

    print("Addition is ",A)
    print("Substraction is ",B)
    print("Multiplication is ",C)
    print("Division is ",D)

    

if __name__ == "__main__":
    main()