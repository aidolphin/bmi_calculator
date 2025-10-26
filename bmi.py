#student please repractics this project 2 times

#step 1 complete

def calculator_bi():
    print("\n--Interactive BMI calculator--")

    #boolean variable to control loop
    is_valid_input = False


    #step 3 add input loop with validation 

    while not is_valid_input:
        try:
            Height_cm = float(input("Enter height in cm: "))
            Weight_kg = float(input("Enter weight in kg: "))

            if Height_cm <= 0 or Weight_kg <= 0:
                print("Error: Height and weight must be positive values.")


                continue

            is_valid_input = True
        except ValueError:
            print("Invalid input. Enter numbers only.")

    #chapter 4 calculations with operator (ch6)
    Height_cm = Height_cm /100
    bmi = Weight_kg / (Height_cm ** 2)


    #chapter 7 making decissions -determine BMI category and advice using if/elif/else.
    category = ""
    advice = ""



    if bmi < 18.5:
        category = "Underweight"
        advice = "Consider balance dite with more calories"

    elif 18.5 <= bmi < 25:
        category = "Normal weight"
        advice = "Keep up the good work with healthy habits!"

    elif 25 <= bmi < 30:
        category = "Overweight"
        advice = "Incorporate regular exercise and watch protions."

    else:
        category = "Overweight"
        advice = "Obese"
        advice = "Seek Professional medical advice for weight management."

    
    print("\n Health Summary")
    print(f"Your BMI : {bmi:.2f}")
    print(f"Category: {category}")
    print(f"Advice: {advice}")
    print("-" * 30)



if __name__ == "__main__":
    calculator_bi()