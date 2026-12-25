def Factors(No):
    Ans = list()

    for i in range(1,No+1,1):

        if(No % i == 0):
            Ans.append(i)

    return Ans
            

def main():
    iNo = int(input("enter a Number:"))

    Result = list(Factors(iNo))

    print(Result)

if __name__ == "__main__":
    main()