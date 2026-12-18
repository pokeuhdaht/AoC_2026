import argparse


def Perilous_Pier(instructions) -> int:

    total_instructions = 0
    for i in instructions:
        print(i)

    return total_instructions





if __name__ == "__main__":
    
    parser = argparse.ArgumentParser(description='Advent of Code 2026 - Day 4')
    parser.add_argument('filename')

    '''
    parser.add_argument('-l','--long',
                        help='Rearanges the output to be the longest output possible.',
                        action='store_true')
    '''
    args = parser.parse_args()

    instructions = []
    with open(args.filename) as f:
        for line in f:
            clean_line = line.rstrip("\n")
            instructions.append(clean_line)
        f.close()

    print(f"Number of Instructions: {Perilous_Pier(instructions)}")