from functools import reduce

MaxNum = lambda L, M :  L if L > M else M

def main():
    Data = [1,2,3,4,5,6]
    RData = reduce(MaxNum, Data)
    print(RData)

if __name__ == "__main__":
    main()
