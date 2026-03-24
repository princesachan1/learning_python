def get_valid_number():
    while True:
        user_input = int(input("Enter a number between 0 to 100: "))
        try:
            if 0<=user_input <=100:
                return user_input
            else:
                print("Error:Enter a number between 0 to 100")
        
        except ValueError:
            print("Error:Input a whole number")
marks = get_valid_number()

if marks >= 90:
    print("Grade A")
elif 80<= marks <= 89:
    print("Grade B")
elif 70<= marks <=79:
    print("Grade C")
elif 60<= marks <= 69:
    print("Grade D")
else:
    print("Grade F")
