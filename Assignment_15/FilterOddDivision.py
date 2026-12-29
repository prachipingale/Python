#OddNumList = lambda L :  L % 2 != 0
ThreeFive = lambda D : D%3 == 0 and D%5 ==0 
    
def main():
    Data = [1,2,3,4,5,6,18,15,21]
    FData = list(filter(ThreeFive, Data))
    print(FData)

if __name__ == "__main__":
    main()
