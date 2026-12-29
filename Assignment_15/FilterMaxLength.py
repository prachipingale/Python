Maxlength = lambda str : len(str) > 5     

def main():
    Data = ["Red","Black","Grey","Yellow"]
    RData = list(filter(Maxlength, Data))
    print(RData)

if __name__ == "__main__":
    main()
