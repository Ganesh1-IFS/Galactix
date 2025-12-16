#addtional problem 1: Check if a Number is Prime
def is_prime(n):
    """Checks if a given number is a prime number."""
    if n <= 1:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True
# Example
print(f"Is 13 prime: {is_prime(13)}")
print(f"Is 10 prime: {is_prime(10)}")