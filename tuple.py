my_tuple = ()
def create_tuple_from_input():
    n = int(input("How many elements do you want in the tuple? "))
    temp_list = []

    for i in range(n):
        value = input(f"Enter element {i+1}: ")

        if value.isdigit():
            value = int(value)
        elif value.replace(".", "", 1).isdigit():
            value = float(value)

        temp_list.append(value)

    return tuple(temp_list)
my_tuple = create_tuple_from_input()
print("Created Tuple:",my_tuple)
        
def length_of_tuple(tpl):
    return len(tpl)
result = length_of_tuple(my_tuple)
print("Length of Tuple:",result)

def print_index_wise_elements_inorder():
    for index, value in enumerate(my_tuple):
        print(f"Index {index}: {value}")
result_3 = print_index_wise_elements_inorder()
print("Index-wise elements in order:",result_3)

def convert_tuple_to_list():
    return list(my_tuple)
result_4 = convert_tuple_to_list()
print("Converted List from Tuple:",result_4)

def adding_element_to_tuple(tpl, element):
    return tpl + element
new_element = input("Enter an element to add to the tuple: ")

try:
    result_5 = adding_element_to_tuple(my_tuple, new_element)
    print("Tuple after adding element:", result_5)
except TypeError:
    print("TypeError: Cannot add element of different type to tuple.")

