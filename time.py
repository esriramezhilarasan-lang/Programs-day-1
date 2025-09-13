


hour = int(input("Enter hour (0-23): "))


if hour < 0 or hour > 23:
    print("Invalid hour. Please enter a value between 0 and 23.")
else:
    
    if 0 <= hour <= 11:
        print("Good Morning")
    elif 12 <= hour <= 16:
        print("Good Afternoon")
    elif 17 <= hour <= 20:
        print("Good Evening")
    else:  
        print("Good Night")