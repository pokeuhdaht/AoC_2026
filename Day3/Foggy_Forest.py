import argparse

def Foggy_Forest():


    return squares





if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Advent of Code 2026 - Day 3")

    parser.add_argument('filename')

    args = parser.parse_args()

    tree_map = {}

    with open(args.filename) as f:
        y = 0
        for line in f:
            input_matrix.insert(y,[])
            x = 0
            clean_line = line.rstrip("\n")
            for char in clean_line:
                input_matrix[y].append(char)
                x += 1
            y += 1
        f.close()

    print(f"Total Squares: {Foggy_Forest(input_matrix)}")