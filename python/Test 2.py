def calculate_rectangle_area(length, width):
    return length * width

def get_dimensions():
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))
    return length, width

# Call functions:
length, width = get_dimensions()
area = calculate_rectangle_area(length, width)
print(f"The area of the rectangle is {area}.")