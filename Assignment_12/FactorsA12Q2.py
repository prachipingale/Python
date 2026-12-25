def Factors(A):
    
     for i in range(1,A + 1,1):
        if(A%i == 0):
            print(i, end=" ") 
         

def main():
    x = int(input("Enter Number : "))
    Factors(x)

if __name__ == "__main__":
    main()