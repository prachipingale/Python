SquareOfNumber = lambda L : L * L

def main():
    Data = [1,2,3,4,5]
    MData = list(map(SquareOfNumber, Data))
    print(MData)

if __name__ == "__main__":
    main()
