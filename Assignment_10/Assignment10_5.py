######################################################################
# 
# Function Name : DisplayOdd
# Description : To accept one number and print all odd numbers till that number
# Input : Integer
# Output : Integer
# Author : Saniya Sopan Katkar
# Date : 24/12/26
#
######################################################################

def DisplayOdd(No):

    for i in range(1, No + 1, 2):
        print(i, end=" ")

def main():

    Num = int(input("Enter number : "))
    DisplayOdd(Num)


if __name__ == "__main__":
    main()