def CountOfDigits(No):

    iCount = 0

    while(No != 0):

        No = No // 10
        iCount = iCount + 1

    return iCount    

   
def main():
    A = int(input("Enter a Number :"))

    Result = CountOfDigits(A) 
    print(Result)

if __name__ == "__main__":
    main() 