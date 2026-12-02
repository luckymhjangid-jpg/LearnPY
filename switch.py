day = "Monday"
match day:
    case "Monday":
        print("start of the work week")
    case "friday":
        print("Almost the weekend")
    case "Saturday" | "Sunday":
        print("Its the weekend!")

    case _:
        print("Just a regular weekday.")