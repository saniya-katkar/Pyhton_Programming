######################################################################
# 
# Function Name : CheckDivisibility
# Description : To accept a number and check whether it is divisible by 3 and 5
# Input : Integer
# Output : Boolean
# Author : Saniya Sopan Katkar
# Date : 24/12/26
#
######################################################################

def CheckDivisibility(No):
    return (No % 3 == 0) and (No % 5 == 0)
    
def main():
    Result = 0
    Num = int(input("Enter number : "))
    
    Result = CheckDivisibility(Num)

    if Result == True:
        print("Divisible by 3 and 5")
    else:
        print("Not divisible by 3 and 5")
    

if __name__ == "__main__":
    main()