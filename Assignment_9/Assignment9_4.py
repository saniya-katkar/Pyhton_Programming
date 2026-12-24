######################################################################
# 
# Function Name : FindCube
# Description : To accept a number a return its cube
# Input : Integer
# Output : Integer
# Author : Saniya Sopan Katkar
# Date : 24/12/26
#
######################################################################

def FindCube(No):

    Ans = 0
    Ans = No*No*No
    return Ans


def main():
    Result = 0
    Num = int(input("Enter number : "))
    
    Result = FindCube(Num)

    print("Cube is : ",Result)


if __name__ == "__main__":
    main()