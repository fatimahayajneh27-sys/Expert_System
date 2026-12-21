
import sys
import time

if len(sys.argv) != 2:
    print("Usage: python environment.py <season>")
    sys.exit(1)

season = sys.argv[1].lower()

seasons = {
    "spring": [10, 22, 14],
    "summer": [20, 38, 25],
    "autumn": [12, 25, 15],
    "winter": [0, 12, 4]
}

if season not in seasons:
    print("Invalid season")
    sys.exit(1)


def generate_temperatures(start, end, count):
    temperatures = []
    step = (end - start) / (count - 1)

    for i in range(count):
        temperature = start + step * i
        temperatures.append(float(temperature))

    return temperatures


morning, afternoon, evening = seasons[season]

first_half = generate_temperatures(morning, afternoon, 24)
second_half = generate_temperatures(afternoon, evening, 25)[1:]

daily_temperatures = first_half + second_half

while True:
    for temperature in daily_temperatures:
        print(round(temperature, 2), flush=True)
        time.sleep(1)
