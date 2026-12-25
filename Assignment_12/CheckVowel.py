def CheckVowel(ch):
    
     if ch in "aeiouAEIOU":
        print("Vowel") 
     else:
         print("Consonant")

def main():
    x = input("Enter Character : ")
    CheckVowel(x)

if __name__ == "__main__":
    main()