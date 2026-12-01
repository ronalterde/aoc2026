#!/usr/bin/env python3

def read_input_numbers_from_file(filename):
    with open(filename) as f:
        input_numbers = [int(i.strip()) for i in f.readlines()]
        return input_numbers


def create_histogram(numbers):
    hist = dict()
    for i in input_numbers:
      if i in hist:
        hist[i] += 1
      else:
        hist[i] = 1
    return hist


def get_three_most_common(hist):
    sorted_hist = sorted(hist.items(), key=lambda t: t[1])
    most_common_tuples = sorted_hist[-3:]
    most_common_numbers = [i[0] for i in most_common_tuples]
    return most_common_numbers


def get_three_least_common(hist):
    sorted_hist = sorted(hist.items(), key=lambda t: t[1])
    least_common_tuples = sorted_hist[:3]
    least_common_numbers = [i[0] for i in least_common_tuples]
    return least_common_numbers


def product_of(iterable):
    product = 1
    for i in iterable:
        product *= i
    return product


if __name__ == "__main__":
    input_numbers = read_input_numbers_from_file("sample.txt")
    hist = create_histogram(input_numbers)

    print("day 01 part 1:", product_of(get_three_most_common(hist)))
    print("day 01 part 2:", product_of(get_three_least_common(hist)))
