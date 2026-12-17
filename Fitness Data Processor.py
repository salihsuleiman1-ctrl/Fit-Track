
import sys
import csv
import pandas as pd
filename = input("fitness_data.csv")

def read_data(filename):
    fitness_data = []

    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            fitness_data.append(row)

    return fitness_data


def main():
    if len(sys.argv) < 2:
        print("Please provide an input filename")
        return

    filename = sys.argv[1]

    fitness_data = read_data(filename)

    print("Fitness data loaded successfully!")
    print(fitness_data)


if __name__ == "__main__":
    main()
