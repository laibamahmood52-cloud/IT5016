def check_age_category(age):
    if age < 13:
        return "Child"
    elif 13 <= age < 20:
        return "Teenager"
    elif 20 <= age < 65:
        return "Adult"
    else:
        return "Senior"

# Example usage:
age = int(input("Enter your age: "))
category = check_age_category(age)
print(f"You are categorized as: {category}")