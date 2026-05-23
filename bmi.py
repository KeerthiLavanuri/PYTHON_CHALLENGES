def calculate_bmi():
    print("--- Simple BMI Calculator ---")
    
    try:
        # 1. Get user input
        weight = float(input("Enter your weight in kg: "))
        height_cm = float(input("Enter your height in cm: "))
        
        # 2. Convert height to meters for the formula
        height_m = height_cm / 100
        
        # 3. Apply the formula: BMI = kg / m^2
        bmi = weight / (height_m ** 2)
        
        # 4. Determine the category
        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi < 25:
            category = "Healthy Weight"
        elif 25 <= bmi < 30:
            category = "Overweight"
        else:
            category = "Obesity"
            
        # 5. Display the result
        print("-" * 30)
        print(f"Your BMI is: {bmi:.2f}")
        print(f"Category: {category}")
        print("-" * 30)

    except ValueError:
        print("Error: Please enter numerical values for weight and height.")

# Run the project
if __name__ == "__main__":
    calculate_bmi()
