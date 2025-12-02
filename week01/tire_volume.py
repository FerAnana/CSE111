"""
Author: Fernando Añaña

Enhancement: I added to exceed the requirements the IF statements to buy a tire if the user wants
to do so, the prices will vary depending if the tire size is from 14 to 22.
"""

import math
from datetime import datetime

# Calculation for the volume are written below

tire_width = int(input("Enter the width of the tire in mm (ex 205): "))
tire_ratio = int(input("Enter the aspect ratio of the tire (ex 60): "))
wheel_diameter = int(input("Enter the diameter of the wheel in inches (ex 15): "))
pi = math.pi
volume = pi * tire_width ** 2 * tire_ratio * (tire_width * tire_ratio + 2540 * wheel_diameter) / 10000000000
buy = ""

#Daytime code

current_date_and_time = datetime.now(tz=None)


#Enhancements: extra credit points, IF statments

if wheel_diameter >= 14 and wheel_diameter < 16:
    print("The prices for that wheel diameter is $120")
    buy = input("Do you want to buy this tires (Yes/No)? ")
    buy = buy.lower()
    if buy == "yes":
        phone = (input("Please enter your phone number: "))
elif wheel_diameter >= 16 and wheel_diameter < 18:
    print("The prices for that wheel diameter is $140")
    buy = input("Do you want to buy this tires (Yes/No)? ")
    buy = buy.lower()
    if buy == "yes":
        phone = (input("Please enter your phone number: "))
        
elif wheel_diameter >= 18 and wheel_diameter < 20:
    print("The prices for that wheel diameter is $160")
    buy = input("Do you want to buy this tires (Yes/No)? ")
    buy = buy.lower()
    if buy == "yes":
        phone = (input("Please enter your phone number: "))
elif wheel_diameter >= 20 and wheel_diameter < 22:
    print("The prices for that wheel diameter is $220")
    buy = input("Do you want to buy this tires (Yes/No)? ")
    buy = buy.lower()
    if buy == "yes":
        phone = (input("Please enter your phone number: "))


# Result

print(f"\nThe approximate volume is {volume:.2f} liters.")

with open ("volume.txt", "at") as volume_file:

    if buy == "yes":
        print(f"{current_date_and_time:%Y-%m-%d}, {tire_ratio}, {tire_width}, {wheel_diameter}, {volume:.2f}, {phone}", file=volume_file)
    else:
        print(f"{current_date_and_time:%Y-%m-%d}, {tire_ratio}, {tire_width}, {wheel_diameter}, {volume:.2f}", file=volume_file)