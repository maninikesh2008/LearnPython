# Match-Case statements(switch): An alternative to using 'elif' statements
#                                 Execute some code if a value matches a 'case'
#                                 Benefits - cleaner and readable syntax

def day_of_week(day):
    if day == 1:
        return "It's Sunday"
    elif day ==2:
        return "It's Monday"
    elif day ==3:
        return "Its Tuesday"
    elif day ==4:
        return "It's Wednesday"
    elif day ==5:
        return "Its Thu"
    elif day ==6:
        return "It's Fri"
    elif day ==7:
        return "Its Sat"
print(day_of_week(4))

# MAtch Case
def day_of_week(day):
    match day:
        case 1:
            return "It's Sunday"
        case 2:
            return "It's Monday"
        case 3:
            return "Its Tuesday"
        case 4:
            return "It's Wednesday"
        case 5:
            return "Its Thu"
        case 6:
            return "It's Fri"
        case 7:
            return "Its Sat"
        # _ in case wildcard
        case _: 
            return "It's not a day"
print(day_of_week(4))

print(day_of_week(5))
print(day_of_week("pizza"))


def is_weekend(day):
    match day:
        case "Sunday":
            return True
        case "Monday":
            return False
        case "Tuesday":
            return False
        case "Wednesday":
            return False
        case "Thu":
            return False
        case "Friday":
            return False
        case "Sat":
            return True
        # _ in case wildcard
        case _: 
            return False
print(is_weekend("Sat"))

def is_weekend(day):
    match day:
        case "Sunday" | "Sat":
            return True
        case "Monday" | "Tuesday" | "Wednesday" | "Thu" | "Friday" :
            return False
        # _ in case wildcard
        case _: 
            return False
print(is_weekend("Friday"))
print(is_weekend("Fri"))