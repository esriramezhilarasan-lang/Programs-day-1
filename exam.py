
total_classes = int(input("Enter total classes held: "))
attended_classes = int(input("Enter total classes attended: "))


attendance_percentage = (attended_classes / total_classes) * 100


print(f"Attendance Percentage: {attendance_percentage:.2f}%")


if attendance_percentage >= 75:
    print("Allowed to sit in exam")
else:
    print("Not allowed to sit in exam")
    