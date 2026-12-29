from functools import reduce

ProductOfNum = lambda D , S : D * S 
    
def main():
    Data = [1,2,3,4,5,6]
    RData = reduce(ProductOfNum, Data)
    print(RData)

if __name__ == "__main__":
    main()
