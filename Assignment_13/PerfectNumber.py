def Perfect(A):
    sum = 0

    for i in range(1, A):
        if A % i == 0:
            sum = sum + i

    if sum == A:
        print("Perfect Number")
    else:
        print("Not Perfect Number")


def main():
    x = int(input("Enter Number: "))
    Perfect(x)


if __name__ == "__main__":
    main()