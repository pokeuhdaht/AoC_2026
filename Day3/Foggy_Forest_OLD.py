import argparse


"""
'''
     This is a  Brute Force  function. I want to find a better solution that would be quicker than this.
'''
"""
def Foggy_Forest(matrix):
    tree = "#"
    ground = "."
    total_squares = 0

    y_num = 0
    for y in matrix:
#        print(f"line number: {y_num}")
        x_num = 0
        for x in y:
            perimeter = 1
#            print("\n")
#            print(f"Y Value: {y_num}    X Value: {x_num}")
#            print(f"starting perimeter: {perimeter}")
            if x == tree:
                while x_num + perimeter < len(matrix[y_num]) and y_num + perimeter < len(matrix):
#                    print(f"Current Perimeter: {perimeter}")
                    if matrix[y_num][x_num + perimeter] == tree and matrix[y_num + perimeter][x_num] == tree and matrix[y_num + perimeter][x_num + perimeter]:
                        total_squares += 1
#                        print(f"Total Squares: {total_squares}")
                        perimeter += 1
                    else:
#                        print(f"No square with at: {y_num},{x_num} with perimeter: {perimeter}")
                        perimeter += 1
                x_num += 1
            else:
#                print(f"No tree at: {y_num},{x_num}")
                x_num +=1
        y_num += 1
                
    return(total_squares)




if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Advent of Code 2026 - Day 3")

    parser.add_argument('filename')

    args = parser.parse_args()

    input_matrix = []

    with open(args.filename) as f:
        y = 0
        for line in f:
            input_matrix.insert(y,[])
            x = 0
            clean_line = line.rstrip("\n")
            for char in clean_line:
#                print(char)
                input_matrix[y].append(char)
                x += 1
#            print(input_matrix[y])
            y += 1
        f.close()

    print(f"Total Squares: {Foggy_Forest(input_matrix)}")


