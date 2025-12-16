#Program 4: Reverse a String without using built-in functions
def reverse_string_manual(s):
    """Reverses a string manually using a loop."""
    reversed_s = ""
    for char in s:
        # Prepend each character to the new string
        reversed_s = char + reversed_s
    return reversed_s
# Example
original_string = "HelloAI"
reversed_string = reverse_string_manual(original_string)
print(f"Original string: {original_string}")
print(f"Reversed string: {reversed_string}")