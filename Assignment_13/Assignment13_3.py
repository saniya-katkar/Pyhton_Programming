def CheckPerfect(No):

    Sum = 0

    for i in range(1,No,1):

        if(No % i == 0):
            Sum = Sum + i

    if(Sum == No):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")     

def main():
    A = int(input("Enter a Number :"))

    CheckPerfect(A)

   
if __name__ == "__main__":
    main()