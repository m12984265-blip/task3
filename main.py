
from operations import calculate
from input_handler import get_numbers, get_operator, ask_continue


def main():

    while True:

        numbers = get_numbers()

        operator = get_operator()

        result = calculate(numbers, operator)

        print("Result:", result)

        answer = ask_continue()

        if answer.lower() == "no":
            print("Calculator finished!")
            break


if __name__ == "__main__":
    main()
