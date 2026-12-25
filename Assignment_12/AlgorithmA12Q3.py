def Addition(A, B):
     return A + B
    
def Substraction(A, B):
    return A - B

def Multiplication(A, B):
    return A*B    

def Division(A, B):
    return A % B

def main():
    x = int(input("Enter 1st Number : "))
    y = int(input("Enter 2nd Number : "))
    print("Addition of two numbers : ",Addition(x,y))
    print("Substraction of two numbers : ",Substraction(x,y))
    print("Multiplication of two numbers : ",Multiplication(x,y))
    print("Division of two numbers : ",Division(x,y))  

if __name__ == "__main__":
    main()