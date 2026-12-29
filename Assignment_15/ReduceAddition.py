from functools import reduce

AdditionOfList = lambda L, M :  L + M

def main():
    Data = [1,2,3,4,5,6]
    RData = reduce(AdditionOfList, Data)
    print(RData)

if __name__ == "__main__":
    main()
