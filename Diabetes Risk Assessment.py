print("DIABETES RISK ASSESSMENT")

age = int(input("Enter age: "))
bmi = float(input("Enter BMI: "))
glucose = int(input("Enter glucose level: "))

if age > 45 and bmi > 25 and glucose > 140:
    print("High Risk of Diabetes")
elif age > 30 and bmi > 23 and glucose > 120:
    print("Moderate Risk of Diabetes")
else:
    print("Low Risk of Diabetes")