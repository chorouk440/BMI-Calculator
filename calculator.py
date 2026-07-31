def calculate_bmi(weight,height):
    height = height/100
    BMI = weight / (height**2)
    if BMI < 18.5:
        category = "Underweight"
    elif BMI < 25:
        category = "Normal Weight"
    elif BMI < 30:
        category = "Overweight"
    else:
        category = "Obese"
    return round(BMI, 2), category
