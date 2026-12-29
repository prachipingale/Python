EvenNumList = lambda L :  L % 2 == 0

def main():
    Data = [1,2,3,4,5,6]
    FData = list(filter(EvenNumList, Data))
    print(FData)

if __name__ == "__main__":
    main()
