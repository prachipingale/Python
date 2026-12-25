def ReverseOfnum(A):

     k = 0
    
     while A>0 :
       d = A % 10  
       k = k * 10 + d     
       A = A//10

     print(k)
         

def main():
    x = int(input("Enter Number : "))
    ReverseOfnum(x)

if __name__ == "__main__":
    main()