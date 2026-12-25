# message = "global value"


# def greet(name):
#     print(message)
# # name and message are local variables to function greet


# def send_email(name):
#     global message
#     message = "b"


# # name and message are local variables to function send_email and they are not same with greet
# message = "c"

message = "Hey there!"


def greet(name):
    global message
    message = "Hello"
    print(f"{message} {name}")


greet("Siva")
print(message)
