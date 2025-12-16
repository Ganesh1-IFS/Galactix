#addtional problem 2: Find All Even Numbers from a List
def find_even_numbers(data_list):
    """Returns a list containing only the even numbers from the input list."""
    even_numbers = [num for num in data_list if num % 2 == 0]
    return even_numbers
# Example
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_list = find_even_numbers(numbers)
print(f"Original list: {numbers}")
print(f"Even numbers: {even_list}")