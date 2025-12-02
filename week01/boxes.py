import math
number_items = int(input("Enter the number of items: "))
items_per_box = int(input("Enter the number of items per box: "))
number_box = number_items / items_per_box

print(f"\n For {number_items} packing {items_per_box} items in each box, you will need {math.ceil(number_box)} boxes.")