
def calculate(numbers, operator):

    result = numbers[0]

    for num in numbers[1:]:

        if operator == "+":
            result += num

        elif operator == "-":
            result -= num

        elif operator == "*":
            result *= num

        elif operator == "/":
            if num == 0:
                return "Cannot divide by zero"
            result /= num

    return result
