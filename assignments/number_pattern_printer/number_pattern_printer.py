# Step 1: Get and validate user input

while True:
    try:
        N = int(input("Enter a number between 1 and 20: "))

        if 1 <= N <= 20:
            break
        else:
            print("Invalid input. Enter a number between 1 and 20.")

    except ValueError:
        print("Please enter a valid whole number.")


# Step 2: Print the upside-down number triangle

print("\nDescending Triangle:")

for row in range(1, N + 1):
    for number in range(N, row - 1, -1):
        print(number, end=" ")
    print()


# Step 3: Print five non-multiples of N

print("\nNon-multiples of", N, ":")

count = 0

for number in range(1, N * 2 + 1):

    if number % N == 0:
        continue

    print(number)

    count += 1

    if count == 5:
        break