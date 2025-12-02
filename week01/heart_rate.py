"""
When you physically exercise to strengthen your heart, you
should maintain your heart rate within a range for at least 20
minutes. To find that range, subtract your age from 220. This
difference is your maximum heart rate per minute. Your heart
simply will not beat faster than this maximum (220 - age).
When exercising to strengthen your heart, you should keep your
heart rate between 65% and 85% of your heart’s maximum rate.
"""

substract = 220
age = int(input("Please enter your age: "))
maximum_rate = 220 - age
lowest_rate = maximum_rate * 0.65 
highest_rate = maximum_rate * 0.85

print(f"\nWhen you exercise to strengthen your heart, you should keep your heart rate between {int(lowest_rate)} and {int(highest_rate)} beats per minute.")