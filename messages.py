"""
8-9
Messages
Make a list containing a series of short text messages. Pass the list to a function called show_messages()
which prints each text message

"""
def show_message(messages):
   if not messages:
       print('no messages')
       return
   
   for message in messages:
       print(f"\n{message}")

messages = ['Hello world', 'I love Python', 'I love functions!']

show_message(messages)

"""
8-10
Sending messages
building on 8-9, write a function called send_messages() that prints each text message and moves
each message to a new list called sent_messages as its printed. After calling the function print both lists
to ensure messaged were moved correctly
"""
sent_messages= []

def send_messages(unsent_messages):
    while unsent_messages:
        message = unsent_messages.pop()
        print(f"Sending message: {message}")
        sent_messages.append(message)


send_messages(messages)
print("Contents of sent messages list", sent_messages)

