Min =  lambda a, b : a if a < b else b

def main():
    x = int(input("Enter Number : "))
    y = int(input("Enter Number : "))
    print(Min(x,y))

if __name__ == "__main__":
    main()