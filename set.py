
def create_set():
    s = set()   # empty set
    n = int(input("Enter number of elements: "))

    for i in range(n):
        value = input("Enter element: ")
        s.add(value)

    return s
result  = create_set()
print("Created Set:", result)

def length_of_set(s):
    return len(s)
result_2 = length_of_set(result)
print("Length of Set:", result_2)

def convert_list_to_set():
    lst = []
    n = int(input("Enter number of elements in list: "))

    for i in range(n):
        value = input("Enter element: ")
        lst.append(value)

    return set(lst)
converted_set = convert_list_to_set()
print("Set conversion ==",converted_set)

def union_between_two_sets():
    set1 = create_set()
    set2 = create_set()
    return set1.union(set2)
union_set = union_between_two_sets()
print("Union of two sets:",union_set)

def intersection_between_two_sets():
    set1 = create_set()
    set2 = create_set()
    return set1.intersection(set2)
inter = intersection_between_two_sets()
print("Intersection of two sets:",inter)

def difference_between_two_sets():
    set1 = create_set()
    set2 = create_set()
    return set1.difference(set2)
diff = difference_between_two_sets()
print("Difference of two sets:",diff)