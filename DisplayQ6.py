import sys

def Display():
    x = int(input("Enter number : "))
    print("Dispaly Data Type : ",type(x))
    print("Display memory address : ",id(x))
    print("Display in bytes : ",sys.getsizeof(x))

def main():
    Display()

if __name__ == "__main__":
    main()
