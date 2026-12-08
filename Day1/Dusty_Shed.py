import sys

def Dusty_Shed(fileName="input.txt"):
    idMap = {}

    with open(fileName) as f:
        for line in f:
            #print(line.strip())
            for line in f:
                num = line.strip()
                if num not in idMap:
                    idMap[num] = 1
                else:
                    idMap[num] = idMap[num] + 1
        f.close()

    idMapDescending = dict(sorted(idMap.items(), key=lambda item: item[1], reverse=True))

    firstThree = list(idMapDescending)[:3]
    x=1
    for i in firstThree:
        x = x*int(i)
    print(x)
    return(x)

if __name__== "__main__":
    if len(sys.argv) < 2:
        Dusty_Shed()
    else:
        Dusty_Shed(sys.argv[1])
