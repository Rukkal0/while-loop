while True:
    user_input = input("Enter a number (or 'exit' to quit): ")
    if user_input.lower() == "exit":
        break
    n = int(user_input)
    if n < 2:
        print("The number is not prime.")
        continue
    is_prime = True
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            is_prime = False
            break
    if is_prime:
        print("The number is prime.")
    else:
        print("The number is not prime.")
