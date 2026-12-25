def CountOfDigits(No):

    Sum = 0

    while(No != 0):
    
        Sum = Sum + No % 10
        No = No // 10
        
       
    return Sum   

   
def main():
    A = int(input("Enter a Number :"))

    Result = CountOfDigits(A) 
    print(Result)

if __name__ == "__main__":
    main()   