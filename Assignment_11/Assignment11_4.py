def Reverse(No):

    Rev = 0

    while(No != 0):
    
        Rev = (Rev * 10) + No % 10
        No = No // 10
        
    return Rev  

   
def main():
    A = int(input("Enter a Number :"))

    Result = Reverse(A) 
    print(Result)

if __name__ == "__main__":
    main() 