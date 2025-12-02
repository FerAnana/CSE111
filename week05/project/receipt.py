import csv
from datetime import datetime

def main():
    try:
        KEY_INDEX = 0
        PRODUCT_INDEX = 1
        PRICE = 2
        total_items = 0
        subtotal = 0
        products_dict = read_dictionary("products.csv", KEY_INDEX)
        print("Shoping way!\n")
        print("Products:")
        with open("request.csv", "rt") as request:
            request = csv.reader(request, delimiter=",")
            next(request)
            for order in request:
                products = products_dict[order[KEY_INDEX]]
                product = products[PRODUCT_INDEX]
                price = float(products[PRICE])
                quantity = int(order[1])
                total_items += quantity
                subtotal += price * quantity
                print(f"{product}: {quantity} @ {price}")
        sale_tax = subtotal * .06
        total = sale_tax + subtotal
        print(f"\nNumber of items: {total_items}")
        print(f"\nSubtotal: {subtotal:.2f}")
        print(f"Sale tax amount: {sale_tax:.2f}")
        print(f"Total: {total:.2f}")
        print("\nThanks for your purchase!")
        print(datetime.now().strftime("%Y-%m-%d %H:%M"))
    except FileNotFoundError as file_not_found:
        print(file_not_found)
    except PermissionError as permission_error:
        print(permission_error)
    except KeyError as key_error:
        print ("\nUnknown product ID in the request.csv file:")
        print (key_error)
        


def read_dictionary(filename, key_column_index):
    products_dict = {}
    with open(filename, "rt") as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=",")
        next(csv_reader)
        for row in csv_reader:
            key_value = row[key_column_index]
            products_dict[key_value] = row
    return products_dict


if __name__ == "__main__":
    main()