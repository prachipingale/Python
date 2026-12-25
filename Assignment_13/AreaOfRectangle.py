def AreaOfRectangle(A, B):
    return A*B    


def main():
    x = int(input("Enter length : "))
    y = int(input("Enter breadth : "))
    print(" Area of Rectangle is : ",AreaOfRectangle(x,y))

if __name__ == "__main__":
    main()