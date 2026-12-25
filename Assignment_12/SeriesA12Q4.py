def Series(A):
    
     for i in range(1,A + 1,1):
        print(i, end=" ") 
         

def main():
    x = int(input("Enter Number : "))
    Series(x)

if __name__ == "__main__":
    main()