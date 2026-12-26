
def get_numbers():

    count = int(input("How many numbers? "))

    numbers = []

    for i in range(count):
        num = float(input(f"Enter number {i + 1}: "))
        numbers.append(num)

    return numbers


def get_operator():
    return input("Enter operator (+, -, *, /): ")


def ask_continue():
    return input("Continue? (yes/no): ")
