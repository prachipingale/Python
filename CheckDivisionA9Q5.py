def Division(A):
    if(A%3==0 & A%5==0):
        print("Divisible by 3 and 5")
    else:
        print("Not Divisible by 3 and 5")
    

def main():
    x = int(input("Enter Number : "))
    
    Division(x)

if __name__ == "__main__":
    main()