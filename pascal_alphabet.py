#!/usr/bin/env python3

import argparse


def generate_pascal(n):
    triangle = []
    for i in range(n):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
        triangle.append(row)
    return triangle


def number_to_letters(num):
    # Excel-like alphabet labels: 1 -> A, 26 -> Z, 27 -> AA
    letters = []
    while num > 0:
        num -= 1
        letters.append(chr(ord("A") + (num % 26)))
        num //= 26
    return "".join(reversed(letters))


def print_alphabet_pascal(triangle):
    text_rows = []
    for row in triangle:
        text_rows.append([number_to_letters(value) for value in row])

    width = len(" ".join(text_rows[-1])) * 2
    for row in text_rows:
        line = " ".join(row)
        print(line.center(width))


def main():
    parser = argparse.ArgumentParser(
        description="Generate Pascal's Triangle with alphabet labels"
    )
    parser.add_argument(
        "-n", "--rows", type=int, required=True, help="Number of rows to generate"
    )
    args = parser.parse_args()

    if args.rows < 1:
        parser.error("Number of rows must be at least 1")

    triangle = generate_pascal(args.rows)
    print_alphabet_pascal(triangle)


if __name__ == "__main__":
    main()
