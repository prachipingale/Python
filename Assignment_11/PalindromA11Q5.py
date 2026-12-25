def Palindrome(A):
 rev = 0
 num = A
    
 while A>0 :
    d = A % 10  
    rev = rev * 10 + d     
    A = A//10

    
 if(rev == num):
  print("Palindrome")
 else:
   print("Not Palindrome")
         

def main():
    x = int(input("Enter Number : "))
    Palindrome(x)

if __name__ == "__main__":
    main()