import csv

def main():
    KEY_INDEX = 0
    NAME_INDEX = 1
    students = read_dictionary("students.csv", KEY_INDEX)
    i_number = input("Pleas enter an I-number: ")
    i_number = i_number.replace("-","")

    if not i_number.isdigit():
        print("Invalid ID number")
    elif len(i_number) > 9:
        print("Invalid ID Number: too many digits")
    elif len(i_number) < 9:
        print("Invalid ID Number: too few digits")

    else:
        if i_number in students:
            student = students[i_number]
            name = student[NAME_INDEX]
            print(f"The student name is {name}")
        else:
            print("No such student")

def read_dictionary(filename, key_column_index):
    s_dictionary = {}
    with open(filename, "rt") as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=",")
        next(csv_reader)
        for row in csv_reader:
            key_value = row[key_column_index]
            s_dictionary[key_value] = row
    return s_dictionary

if __name__ == "__main__":
    main()