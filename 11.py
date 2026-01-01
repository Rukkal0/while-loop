count = 0
while count < 3:
    entry = input("Enter a name: ")

    if entry.lower() == "good luck":
        count += 1
        if count < 3:
            print(f"You typed the same word {count} times.")
        else:
            print("You typed good luck three times.")
