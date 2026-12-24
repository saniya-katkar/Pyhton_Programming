######################################################################
# 
# Function Name : chkGreater
# Description : To compare two numbers and return the greater one
# Input : Integer, Integer
# Output : String
# Author : Saniya Sopan Katkar
# Date : 24/12/26
#
######################################################################

def chkGreater(No1, No2):

    if No1 > No2:
        print(No1,"is greater")
    else:
        print(No2,"is greater")

def main():
    Num1 = int(input("Enter first number : "))
    Num2 = int(input("Enter second number : "))

    chkGreater(Num1, Num2)

if __name__ == "__main__":
    main()