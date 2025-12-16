#addtional problem 5: List to Dictionary with Square Values
def list_to_square_dict(numbers_list):
    """Creates a dictionary where keys are numbers and values are their squares."""
    square_dict = {}
    for number in numbers_list:
        square_dict[number] = number ** 2
    return square_dict
# Example
input_list = [2, 4, 6, 8]
result_dict = list_to_square_dict(input_list)
print(f"Input list: {input_list}")
print(f"Resulting dictionary: {result_dict}")