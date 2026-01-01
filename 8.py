import random
while True:
    a = random.randint(1, 30)
    b = random.randint(1, 30)
    user_input = input(f"What is {a} x {b}? (type 'exit' to stop): ")
    if user_input.lower() == "exit":
        print("Quiz ended.")
        break
    if int(user_input) == a * b:
        print("Correct!")
    else:
        print("Incorrect, try again.")