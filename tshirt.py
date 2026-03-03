"""
Write a function called make_shirt() that accepts a size and the text of a message to be printed
on the shirt. The function should print a sentence summarizing the size of the shirt and the message printed on it.

call the function once using positional arguments to make a shirt. Call the function a time
using keyword arguments
"""

def make_shirt(size="large", text="I love python!"):
    print(f"Making a {size} shirt with {text} printed on it.")

make_shirt('medium', 'hello')
make_shirt(size="small", text="keyword arguments are awesome")
#medium and large shirts with default text
make_shirt(size="medium")
make_shirt(size="large")
#any size shirt with new message
make_shirt(text = "I wanna be a different message!")

"""
8-4

Modify make_shirts() so that shirts are large by default and the default message is
"I love python" Make a medium and large shirt with the default message,
 and a shirt of any size with a different message
"""
