#addtional problem 4: Remove Duplicates from a List without using set()
def remove_duplicates_manual(data_list):
    """Removes duplicate elements from a list without using the set() function."""
    seen = []
    for item in data_list:
        if item not in seen:
            seen.append(item)
    return seen
# Example
data = [1, 2, 2, 3, 4, 1, 5, 4, 6]
unique_data = remove_duplicates_manual(data)
print(f"Original list: {data}")
print(f"List without duplicates: {unique_data}")