import math
import fnmatch

def gen(letter_pool, length):
    perms = [str(c) for c in letter_pool]

    for i in range(1, length):
        new = []
        for base in perms.copy():
            for l in letter_pool:
                new.append(base + l)

        perms = new

    return perms

def check(bad_barcode, instructions):
    repeat = math.ceil(len(bad_barcode) / len(instructions))
    expanded = str(instructions * repeat)[:len(bad_barcode)]
    return fnmatch.fnmatch(expanded, bad_barcode)

def find_min_instructions(bad_barcode):
    letter_pool = set([c for c in bad_barcode if c != '?']) or set('b')

    for length in range(1, len(bad_barcode)+1):
        print(f'length now {length}')

        possibles = gen(letter_pool, length)
        for p in possibles:
            if check(bad_barcode, p):
                #print(bad_barcode, p, length)
                return length

def solve(data, part):
    lengths = []

    if part==2:
        data = [''.join(data)]

    for bad_barcode in data:
        length = find_min_instructions(bad_barcode)
        if not length: 
            print(f'failed to find a min length for {bad_barcode}')
        else:
            lengths.append(length)

    print(len(lengths), sum(lengths))
    return sum(lengths)