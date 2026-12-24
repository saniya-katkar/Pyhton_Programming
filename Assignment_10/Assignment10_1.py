######################################################################
# 
# Function Name : DisplayTable
# Description : To accept one number and print multiplication table of that number.
# Input : Integer
# Output : Integer
# Author : Saniya Sopan Katkar
# Date : 24/12/26
#
######################################################################

def DisplayTable(No):
    for i in range(1, 11):
        print(No * i, end=" ")

def main():
    Num = int(input("Enter number : "))
    DisplayTable(Num)

if __name__ == "__main__":
    main()