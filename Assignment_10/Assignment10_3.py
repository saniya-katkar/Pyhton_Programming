######################################################################
# 
# Function Name : Factorial
# Description : To accept one number and print factorial of that number.
# Input : Integer
# Output : Integer
# Author : Saniya Sopan Katkar
# Date : 24/12/26
#
######################################################################

def Factorial(No):
    iFact = 1

    for i in range(1,No+1):
        iFact = iFact * i

    return iFact

def main():

    Num = int(input("Enter number : "))

    Result = Factorial(Num)
    print("Factorial is :", Result)


if __name__ == "__main__":
    main()