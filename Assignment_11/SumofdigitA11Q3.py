def SumOfDigit(A):

     k = 0
    
     for i in range(0,len(A),1):
        k += int(A[i]) 
            
    
     print(k)
         

def main():
    x = str(input("Enter Number : "))
    SumOfDigit(x)

if __name__ == "__main__":
    main()