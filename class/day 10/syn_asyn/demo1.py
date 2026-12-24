import time 

def get_message():
    time.sleep(5)
    return "hello world"

print("application is started")

message = get_message()

print(message)

print("application is completed")
