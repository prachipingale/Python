def OddNum(A):
    for i in range(1,A + 1,2):
       print(i, end=" ")

def main():
    x = int(input("Enter Number : "))
    OddNum(x)

if __name__ == "__main__":
    main()