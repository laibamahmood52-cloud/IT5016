def main():
    # Call previous functions
    name, age = get_user_data()
    user_id = generate_unique_id()
    print(f"User {name} with ID {user_id} has been registered.")

    length, width = get_dimensions()
    area = calculate_rectangle_area(length, width)
    print(f"Rectangle area: {area}")

    category = check_age_category(age)
    print(f"{name} is categorized as: {category}")

# Run main
if __name__ == "__main__":
    main()