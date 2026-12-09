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


def Fulminating_Farmland_Pt2(filename):

    longest_order = ['r','v','b','g','y','o']
    waypoints = ['r','o','y','g','b','v']
    distance = 0
    
    input_string = ""
    with open(filename) as f:
        input_string = f.read()
        f.close()


    # This sorts the input.txt word
    order_map = {char: index for index, char in enumerate(longest_order)}
    sorted_chars = sorted(input_string, key=lambda c: order_map[c])

    loop = 0
    num = 0
    while num != len(sorted_chars):
        if sorted_chars[num] == waypoints[loop]:
            distance +=6
            num +=1
        else:
            while sorted_chars[num] != waypoints[loop]:
                loop += 1
                if loop == 6:
                    loop = 0
                distance += 1
            num +=1       
    return(distance)


if __name__ == "__main__":

    parser = argparse.ArgumentParser(description='Advent of Code 2026 - Day 2')
    parser.add_argument('filename')

    parser.add_argument('-l','--long',
                        help='Rearanges the output to be the longest output possible.',
                        action='store_true')

    args = parser.parse_args()

    if args.long:
        print(Fulminating_Farmland_Pt2(args.filename))
    else:
        print(Fulminating_Farmland(args.filename))