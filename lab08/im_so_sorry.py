def blocks(n):
    return 0 if n <= 0 else blocks(n - 1) + n
#recursion function to determine how many blocks are needed to make a pyramid of height n.
def sum_of_digits(n):
    if n < 10:
        return n
    return (n % 10 + sum_of_digits(n // 10))
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
def is_palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])
def print_count_down(n):
    if n < 0:
        return
    print(n)
    print_count_down(n - 1)
print(blocks(8))
print(blocks(0))
print(blocks(-1))
print(blocks(1))
#function calls to test recursive blocks function