def create_list():
    n = int(input("How many elements do you want in the list? "))
    my_list = []

    for i in range(n):
        value = input(f"Enter element {i+1}: ")

        if value.isdigit():
            value = int(value)
        elif value.replace(".", "", 1).isdigit():
            value = float(value)

        my_list.append(value)

    return my_list


def sum_of_elements_in_list(lst):
    total = 0
    for element in lst:
        if isinstance(element, (int, float)):
            total += element
    return total


def average_of_elements_in_list(lst):
    total = 0
    count = 0
    for element in lst:
        if isinstance(element, (int, float)):
            total += element
            count += 1
    if count == 0:
        return 0
    return total / count


def find_max_in_list(lst):
    max_value = None
    for element in lst:
        if isinstance(element, (int, float)):
            if max_value is None or element > max_value:
                max_value = element
    return max_value


def find_min_in_list(lst):
    min_value = None
    for element in lst:
        if isinstance(element, (int, float)):
            if min_value is None or element < min_value:
                min_value = element
    return min_value


def insert_element_at_position(lst):
    element = input("Enter the element to insert: ")

    if element.isdigit():
        element = int(element)
    elif element.replace(".", "", 1).isdigit():
        element = float(element)

    position = int(input("Enter position (0-based index): "))

    if 0 <= position <= len(lst):
        lst.insert(position, element)
        print("Element inserted successfully.")
    else:
        print("Invalid position.")


def delete_element_at_position(lst):
    position = int(input("Enter position to delete: "))

    if 0 <= position < len(lst):
        deleted = lst.pop(position)
        print(f"Element '{deleted}' deleted.")
    else:
        print("Invalid position.")


def reverse_all_elements_in_list(lst):
    lst.reverse()
    return lst


# -------- MAIN PROGRAM --------

my_list = create_list()
print("Created List:", my_list)

print("Sum:", sum_of_elements_in_list(my_list))
print("Average:", average_of_elements_in_list(my_list))
print("Maximum:", find_max_in_list(my_list))
print("Minimum:", find_min_in_list(my_list))

insert_element_at_position(my_list)
print("After insertion:", my_list)

delete_element_at_position(my_list)
print("After deletion:", my_list)

print("Reversed List:", reverse_all_elements_in_list(my_list))
