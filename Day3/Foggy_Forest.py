import argparse


def Foggy_Forest(coordinates):
    
    squares = 0
    
    for y, x_values in coordinates.items():
        possible_coords = len(x_values)
        for x1 in x_values:
            for x2 in x_values:
                if x2 > x1:
                    d = x2 - x1
                    if y+d in coordinates and x2 in coordinates[y+d] and x1 in coordinates[y+d]:
                        #print(f"x1 = {x1} | x2 = {x2}, {coordinates[y+d]}")
                        #print(f"y1 = {y} | y2 = {y+d}")
                        #print("----------------------")
                        squares += 1
    return squares





if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Advent of Code 2026 - Day 3")
    parser.add_argument('filename')
    parser.add_argument('-r','--rotated')
    args = parser.parse_args()



    tree = "#"
    tree_coordinates = {}

    with open(args.filename) as f:
        y = 0
        tree_count = 0
        for line in f:
            x = 0
            clean_line = line.rstrip("\n")
            if tree in clean_line:
                tree_coordinates[y] = []
            for char in clean_line:
                if char == tree:
                    tree_coordinates[y].append(x)
                x += 1
            y += 1
        f.close()

    print(f"Total Squares: {Foggy_Forest(tree_coordinates)}")