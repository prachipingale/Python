def ChkGreater(a, b):
    if(a > b):
      print(a,"is greater")
    else:
      print(b,"is greater")

def main():
    x = int(input("Enter First Number : "))
    y = int(input("Enter Second Number : "))
    ChkGreater(x,y)

if __name__ == "__main__":
    main()