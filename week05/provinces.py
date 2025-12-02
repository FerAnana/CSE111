def main():

    provinces_list = read_provinces("provinces.txt")
    
    print(provinces_list)

    provinces_list.pop(0)

    provinces_list.pop

    for i in range(len(provinces_list)):
        if provinces_list[i] == "AB":
            provinces_list[i] = "Alberta"

        count = provinces_list.count("Alberta")

    print(f"\nAlberta occurs {count} times in the modified list.")

def read_provinces(filename):
    
    provinces_list = []

    with open("provinces.txt", "rt") as provinces_file:
    
        for province in provinces_file:
            clean_province = province.strip()
            provinces_list.append(clean_province)
    return provinces_list

if __name__ == "__main__":
    main()