import argparse

def Dusty_Shed(filename="input.txt", least = False):
    idMap = {}

    with open(filename) as f:
        for line in f:
            for line in f:
                num = line.strip()
                if num not in idMap:
                    idMap[num] = 1
                else:
                    idMap[num] = idMap[num] + 1
        f.close()
    if least == False:
        idMapSorted = dict(sorted(idMap.items(), key=lambda item: item[1], reverse=True))
    else:
        idMapSorted = dict(sorted(idMap.items(), key=lambda item: item[1]))

    firstThree = list(idMapSorted)[:3]
    x=1
    for i in firstThree:
        x = x*int(i)
    print(x)
    return(x)

if __name__== "__main__":
    parser = argparse.ArgumentParser(description='Advent of Code 2026 - Day 1')

    parser.add_argument('filename')
    parser.add_argument('-l','--least', 
                        help='Signifies using the least three common IDs',
                        action="store_true")

    args = parser.parse_args()

    if args.least:
        Dusty_Shed(args.filename,True)
    else:
        Dusty_Shed(args.filename)