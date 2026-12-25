def DisplayGrades(A):
    if A >= 75 :
        print("Distinction")
    elif A>= 60:
       print("First Class")
    elif A>= 50: 
        print("Second class")
    else:
        print("Fail")

def main():
    x = int(input("Enter Marks: "))
    DisplayGrades(x)


if __name__ == "__main__":
    main()