while True:
    try:
        year_input = input("Enter year (or 'q' to quit): ")
        if year_input.lower() == 'q':
            break
        year = int(year_input)

        
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            print("Leap Year")
        else:
            print("Not a Leap Year")
    except ValueError:
        print("Please enter a valid year.")