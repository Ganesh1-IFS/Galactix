#addtional problem 3: Check Palindrome
def is_palindrome(value):
    """Checks if a string or number is a palindrome."""
    # Convert to string first (handles both string and number input)
    s = str(value)
    # Compare the string with reversed version using slicing
    return s == s[::-1]
# Example
print(f"Is 'madam' a palindrome? {is_palindrome('madam')}")
print(f"Is 121 a palindrome? {is_palindrome(121)}")
print(f"Is 'hello' a palindrome? {is_palindrome('hello')}")
