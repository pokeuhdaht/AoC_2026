import argparse


def Fulminating_Farmland(filename):

    waypoints = ['r','o','y','g','b','v']
    distance = 0

    with open(filename) as f:
        loop = 0
        num = 0
        path = f.read()
        while num != len(path):
            if path[num] == waypoints[loop]:
                distance +=6
            else:
                while path[num] != waypoints[loop]:
                    loop += 1
                    if loop == 6:
                        loop = 0
                    distance += 1
            num +=1       
        f.close()

    return(distance)


if __name__ == "__main__":

    parser = argparse.ArgumentParser(description='Advent of Code 2026 - Day 2')
    parser.add_argument('filename')

    args = parser.parse_args()

    print(Fulminating_Farmland(args.filename))