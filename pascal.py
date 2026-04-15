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


def print_pascal(triangle):
    width = len(" ".join(map(str, triangle[-1]))) * 2
    for row in triangle:
        line = " ".join(map(str, row))
        print(line.center(width))


def main():
    parser = argparse.ArgumentParser(description="Generate Pascal's Triangle")
    parser.add_argument(
        "-n", "--rows", type=int, required=True, help="Number of rows to generate"
    )
    args = parser.parse_args()

    if args.rows < 1:
        parser.error("Number of rows must be at least 1")

    triangle = generate_pascal(args.rows)
    print_pascal(triangle)


if __name__ == "__main__":
    main()
