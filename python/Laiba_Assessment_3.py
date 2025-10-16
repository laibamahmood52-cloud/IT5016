import random

# Task 1: Input and Unique ID Generation
def get_user_data():
    name = input("Enter your name: ") #enter name
    age_str = input("Enter your age: ") #enter age
    return name, age_str

def generate_unique_id():
    return random.randint(10000000, 99999999)  # generate random uniqe id

# Task 2: Mathematical Computations
def calculate_rectangle_area(length, width): #calculae the rectangle area
    return length * width

def get_dimensions():
    length = float(input("Enter length: ")) # enter length
    width = float(input("Enter width: ")) # enter width
    return length, width

# Task 3: Conditions and Control Structures
def check_age_category(age):
    if age < 13:
        return "Child"
    elif age < 20:
        return "Teenager"
    elif age < 65:
        return "Adult"
    else:
        return "Senior"

# Task 4: Main Program 
def main():
    name, age_str = get_user_data()
    age = int(age_str) 
    user_id = generate_unique_id()
    print(f"User {name} with ID {user_id} has been registered.")

    length, width = get_dimensions()
    area = calculate_rectangle_area(length, width)
    print(f"Rectangle area: {area}")

    category = check_age_category(age)
    print(f"{name} is categorized as: {category}")

# Run the main program
main()
