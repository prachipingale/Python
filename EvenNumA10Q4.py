def EvenNum(A):
    for i in range(2,A +1,2):
       print(i, end=" ")

def main():
    x = int(input("Enter Number : "))
    EvenNum(x)

if __name__ == "__main__":
    main()