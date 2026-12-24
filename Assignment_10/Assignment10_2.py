######################################################################
# 
# Function Name : SumNatural
# Description : To accept one number and print sum of first N natural numbers
# Input : Integer
# Output : Integer
# Author : Saniya Sopan Katkar
# Date : 24/12/26
#
######################################################################

def SumNatural(No):
    iSum = 0

    for i in range(1, No + 1):
        iSum = iSum + i

    return iSum

def main():

    Num = int(input("Enter number : "))

    Result = SumNatural(Num)
    print("Sum is :", Result)


if __name__ == "__main__":
    main()