


marks = float(input("Enter marks percentage: "))
income = float(input("Enter family income: "))


if marks >= 85 and income <= 200000:
    print("Full Scholarship")
elif marks >= 70 and income <= 500000:
    print("Half Scholarship")
else:
    print("No Scholarship")