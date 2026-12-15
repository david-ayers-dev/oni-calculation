from calculator import geyser_average_per_cycle


def ask_float(prompt, minimum=None, maximum=None):
    while True:
        raw = input(prompt)
        try:
            value = float(raw)
        except ValueError:
            print("Please enter a number.")
            continue

        if minimum is not None and value < minimum:
            print(f"Value must be at least {minimum}.")
            continue
        if maximum is not None and value > maximum:
            print(f"Value must be at most {maximum}.")
            continue

        return value

def main():
    rate = ask_float("Rate while erupting (kg/cycle): ")
    iteration_percent = ask_float("Iteration percent (e.g. 50): ") / 100
    year_percent = ask_float("Year percent (e.g. 50): ") / 100

    average = geyser_average_per_cycle(rate, iteration_percent, year_percent)
    print(f"Average output: {average:.2f} kg/cycle")


if __name__ == "__main__":
    main()