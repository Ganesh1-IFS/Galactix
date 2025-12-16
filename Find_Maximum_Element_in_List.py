#PROGRAM 2: Find Maximum Element in a List
def find_max_element(data_list):
    """Finds the maximum element in a list without using the built-in max()."""
    if not data_list:
        return None # Handle empty list
    
    max_val = data_list[0]
    for element in data_list[1:]:
        if element > max_val:
            max_val = element
    return max_val

# Example Usage
numbers = [4, 10, 3, 55, 9, 21]
max_element = find_max_element(numbers)
print(f"The list is {numbers}. The maximum element is: {max_element}")