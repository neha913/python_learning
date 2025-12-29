# Generator Examples

# 1. Fibonacci Generator - Infinite Sequence
def fibonacci_generator():
    """
    Generator function that produces an infinite sequence of Fibonacci numbers.
    """
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


# 2. Infinite Multiples Generator
def infinite_multiples(n):
    """
    Generator function that yields multiples of the given base value indefinitely.
    
    Args:
        n: The base value whose multiples will be generated
    
    Yields:
        Multiples of n: n, 2*n, 3*n, 4*n, ...
    """
    multiplier = 1
    while True:
        yield n * multiplier
        multiplier += 1


# 3. Repeat Word Generator
def repeat_word(word, times):
    """
    Generator function that yields the given word a specified number of times.
    
    Args:
        word: The word to repeat
        times: The number of times to yield the word
    
    Yields:
        The word repeated 'times' number of times
    """
    for _ in range(times):
        yield word


# Example Usage and Testing

if __name__ == "__main__":
    print("=" * 50)
    print("1. Fibonacci Generator - First 10 numbers:")
    print("=" * 50)
    fib_gen = fibonacci_generator()
    for i in range(10):
        print(next(fib_gen))
    
    print("\n" + "=" * 50)
    print("2. Infinite Multiples Generator (n=3):")
    print("=" * 50)
    multiples_gen = infinite_multiples(3)
    for i in range(10):  # Print first 10 multiples
        print(next(multiples_gen))
    
    print("\n" + "=" * 50)
    print("3. Repeat Word Generator:")
    print("=" * 50)
    word_gen = repeat_word("hello", 5)
    for word in word_gen:
        print(word)
