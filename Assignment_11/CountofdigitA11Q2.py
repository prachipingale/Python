def CountOfDigit(A):

     k = 0
    
     for i in range(0,len(A),1):
        k += 1
            
    
     print(k)
         

def main():
    x = str(input("Enter Number : "))
    CountOfDigit(x)

if __name__ == "__main__":
    main()