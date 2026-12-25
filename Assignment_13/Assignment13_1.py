def Area(L,W):
    
    return L * W

def main():

    Length = float(input("Enter Length of rectangle :"))
    Width = float(input("Enter Width of Rectangle :"))

    Result = Area(Length,Width)
    print("Area of Rectangle is ",int(Result))

if __name__ == "__main__":
    main()