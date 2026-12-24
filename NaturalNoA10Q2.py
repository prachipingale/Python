def SumOfNatural(A):
    sum = 0
    for i in range(1,A +1):
       sum = sum + i

    return sum

def main():
    x = int(input("Enter Number : "))
    print(SumOfNatural(x))

if __name__ == "__main__":
    main()