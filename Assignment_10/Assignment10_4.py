######################################################################
# 
# Function Name : DisplayEven
# Description : To accept one number and print all even numbers till that number
# Input : Integer
# Output : Integer
# Author : Saniya Sopan Katkar
# Date : 24/12/26
#
######################################################################

def DisplayEven(No):

    for i in range(2, No + 1, 2):
        print(i, end=" ")

def main():

    Num = int(input("Enter number : "))

    DisplayEven(Num)


if __name__ == "__main__":
    main()