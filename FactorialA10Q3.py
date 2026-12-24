def Factorial(A):
    fact = 1
    for i in range(1,A +1):
       fact = fact * i

    return fact

def main():
    x = int(input("Enter Number : "))
    print(Factorial(x))

if __name__ == "__main__":
    main()