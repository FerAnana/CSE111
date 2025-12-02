import math

def main():
    names = ["#1Picnic 6.83 10.16 0.28", "#1Tall 7.78 11.91 0.43", "#2 8.73 11.59 0.45", "#2.5 10.32 11.91 0.61",
            "#3Cylinder 10.79 17.78 0.86", "#5 13.02 14.29 0.83", "#6Z 5.40 8.89 0.22", "#8Zshort 6.83 7.62 0.26",
            "#10 15.72 17.78 1.53", "#211 6.83 12.38 0.43", "#300 7.62 11.27 0.38", "#303 8.10 11.11 0.42"]
    best_cost = -1
    best_storage = -1
    storage_name = ""
    cost_name = ""
    for dimension in names:
        dimension = dimension.split()
        can_name = dimension[0]
        radius = float(dimension[1])
        height = float(dimension[2])
        cost = float(dimension[3])

        if compute_storage_efficiency(radius, height) > best_storage:
            best_storage = compute_storage_efficiency(radius, height)
            storage_name = can_name
        if compute_cost_efficiency(radius, height, cost) > best_cost:
            best_cost = compute_cost_efficiency(radius, height, cost)
            cost_name = can_name
        print(f"{can_name} - Storage efficiency: {compute_storage_efficiency(radius, height):.2f}. Cost efficiency: {compute_cost_efficiency(radius, height, cost):.2f}.")
    print(f"\nThe can with the best storage efficiency is: {storage_name}")
    print(f"The can with the best cost efficiency is: {cost_name}")

def compute_cost_efficiency(radius, height, cost):
    cost_efficiency = compute_volume(radius, height) / cost
    return cost_efficiency

def compute_storage_efficiency(radius, height):
    storage_eff = compute_volume(radius, height) / compute_surface_area(radius, height)
    return storage_eff
def compute_volume(radius, height):
    volume = math.pi * radius **2 * height
    return volume

def compute_surface_area(radius, height):
    area = 2 * math.pi * radius * (radius + height)
    return area

main()