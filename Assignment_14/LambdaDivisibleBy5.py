Division =  lambda a : a % 5 == 0

def main():
    x = int(input("Enter Number : "))
    
    print(Division(x))

if __name__ == "__main__":
    main()