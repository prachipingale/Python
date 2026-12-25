def AreaOfCircle(A, B = 3.14):
    return B*A*A   


def main():
    x = int(input("Enter Radius : "))
    print(" Area of Circle is : ",AreaOfCircle(x))

if __name__ == "__main__":
    main()