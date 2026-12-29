#OddNumList = lambda L :  L % 2 != 0
CountEven = lambda D : D%2 == 0 
    
def main():
    Data = [1,2,3,4,5,6,7,8]
    FData = len(list(filter(CountEven, Data)))
    print(FData)

if __name__ == "__main__":
    main()
