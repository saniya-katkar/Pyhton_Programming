def PrimeOrNot(No):

    Result = True

    for i in range(2,(int(No/2)+1),1):

        if(No % i == 0):
            Result = False

    return Result      

def main():
    A = int(input("Enter a Number :"))

    Ans = PrimeOrNot(A)

    if(Ans == True):
        print("Number is Prime")
    else:
        print("Not prime")    

if __name__ == "__main__":
    main()    