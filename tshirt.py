"""
Write a function called make_shirt() that accepts a size and the text of a message to be printed
on the shirt. The function should print a sentence summarizing the size of the shirt and the message printed on it.

call the function once using positional arguments to make a shirt. Call the function a time
using keyword arguments
"""

def make_shirt(size, text):
    print(f"Making a {size} shirt with {text} printed on it.")

make_shirt('medium', 'hello')

make_shirt(size="small", text="keyword arguments are awesome")