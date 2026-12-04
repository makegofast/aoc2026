import math

def print_map(map):
    for row in range(0, max(map, key=lambda i: i[0])[0]+1):
        for col in range(0, max(map, key=lambda i: i[1])[1]+1):
            print(map[row, col] if (row, col) in map else '.', end='')
        print()

def check_for_squareness(map, a, b, part):
    squares = {} 

    for b in b:
        if part==1:
            if a[0] != b[0]:
                continue

            dist = b[1] - a[1]
            c = (a[0]+dist, a[1]+dist)
            d = (a[0]+dist, a[1])

        else:
            delta_r = b[0] - a[0]
            delta_c = b[1] - a[1]

            c = (b[0] + delta_c, b[1] - delta_r)
            d = (a[0] + delta_c, a[1] - delta_r)

        corners = set([a, b, c, d])
        corners = sorted(corners)
        #print(f'checking corners {corners}')

        if min(c[0], c[1], d[0], d[1]) < 0 or len(corners) != 4:
            #print(f'out of bounds {corners}')
            continue

        if c in map and d in map and math.dist(a, b) == math.dist(b, c) and len(set(corners)) == 4:
            #print(f'found square for {corners}')
            key = ' -> '.join([f'{c[0]},{c[1]}' for c in corners])
            squares[key] = corners

    return squares

def solve(data, part):
    squares = {} 
    map = {} 

    for row, line in enumerate(data):
        for col, c in enumerate(line):
            if c == '#':
                map[(row, col)] = c

    #print_map(map)

    for a in map:
        b = [p for p in map if p != a]
        corners = check_for_squareness(map, a, b, part)
        if corners:
            squares = squares | corners

    #print(squares)

    #print('total_squares: ', len(squares.items()))

    return len(squares.items()) 