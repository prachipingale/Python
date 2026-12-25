def PrimeNum(A):

    if A <= 1:
        print(A,"is not prime number")
    else:
        for i in range(2, A):
          if A % i == 0:
            print(A,"is not prime number")
            break

        else:
           print(A," is prime number")

def main():
    x = int(input("Enter Number : "))
    PrimeNum(x)

if __name__ == "__main__":
    main()