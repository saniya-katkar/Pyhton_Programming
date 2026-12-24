######################################################################
# 
# Function Name : FindSquare
# Description : To accept a number a return its square
# Input : Integer
# Output : Integer
# Author : Saniya Sopan Katkar
# Date : 24/12/26
#
######################################################################


def FindSquare(No):

    Ans = 0
    Ans = No*No
    return Ans


def main():
    Result = 0
    Num = int(input("Enter number : "))
    
    Result = FindSquare(Num)

    print("Sqaure is : ",Result)


if __name__ == "__main__":
    main()