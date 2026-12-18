#!/usr/bin/env python3
# Created By: Bryson Grant
# Date: 12/08/26
# This program gets the height and base of a triangle and calculates the hypotenuse
# using the pythagorean theorem

import math


def pythagorean_theorem(a, b):
    # Calculate c²
    c_squared = (a**2) + (b**2)

    # Square root the new value to find hypotenuse
    hypotenuse = math.sqrt(c_squared)

    # return the new value to main
    return hypotenuse


def main():
    # Get the height and base from the user
    height = input("Enter the height (cm): ")
    base = input("Enter the base (cm): ")

    try:
        # See if they entered valid positive numbers
        height_flo = float(height)
        base_flo = float(base)

        if height_flo < 0 or base_flo < 0:
            print("Please enter a valid positive decimal number")
        else:
            hypotenuse = pythagorean_theorem(height_flo, base_flo)
            print(
                "The hypotenuse of this right angle triangle is {:.2f}cm".format(
                    hypotenuse
                )
            )

    except:
        print("Please enter a valid decimal number")


if __name__ == "__main__":
    main()
