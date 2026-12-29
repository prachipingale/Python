Threemax =  lambda a, b, c : a if a > b and a > c else b if b > c else c

def main():
    x = int(input("Enter Number : "))
    y = int(input("Enter Number : "))
    z = int(input("Enter Number : "))
    print(Threemax(x,y,z))

if __name__ == "__main__":
    main()