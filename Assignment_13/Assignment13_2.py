def Area(R):

    pie = 3.14

    return float(pie * R * R)

def main():
    Radius = int(input("Enter Radius of Circle :"))
    
    Result = Area(Radius)
    
    print("Area of a Circle is ",Result)
    
if __name__ == "__main__":
    main()