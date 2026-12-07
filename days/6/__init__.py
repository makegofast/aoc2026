import math
import heapq
import fnmatch

def dijkstra(graph, start, end):
    # Priority queue stores tuples of (cumulative_cost, current_node, path_taken)
    pq = [(0, start, [start])]
    visited = set()

    while pq:
        cost, current, path = heapq.heappop(pq)

        # If we reached the target node, return immediately
        if current == end:
            return cost, path

        if current in visited:
            continue
        visited.add(current)

        # Explore neighbors
        for neighbor, weight in graph.get(current, []):
            if neighbor not in visited:
                heapq.heappush(pq, (cost + weight, neighbor, path + [neighbor]))

    # Return infinity and an empty path if the target is unreachable
    return float('inf'), []

def print_grid(grid):
    for row in grid:
        print(' '.join([str(v) for v in row]))

def find_in_grid(grid, i):
    for r, row in enumerate(grid):
        for c, v in enumerate(row):
            if v == i:
                print(f'find_in_grid {i} = x={c}, y={r}')
                return (c, r)

def op_rotate(grid):
    return [list(row) for row in zip(*grid[::-1])]

def op_flip_v(grid):
    return [row[::-1] for row in grid]

def op_flip_h(grid):
    return grid[::-1]

def align_grid(grid):
    ops = [op_flip_h, op_flip_v, op_rotate]

    for _ in range(4):
        for op in ops:
            e1 = (47,30) 
            e2 = (29,59) 
            e3 = (56,35)

            l1 = find_in_grid(grid, 1)
            l2 = find_in_grid(grid, 2)
            l3 = find_in_grid(grid, 3)

            if l2[0] < l1[0] < l3[0] and l1[1] < l3[1] < l2[1]:
                print('grid is aligned')

                offset_x, offset_y = e1[0]-l1[0], e1[1]-l1[1]
                return grid, offset_x, offset_y

            print(op)
            grid = op(grid)
            print_grid(grid)
        
def populate_grid(map):
    grid = []
    corners = [k for k, v in map.items() if len(v)==2]
    #print('corners', corners)

    tl = corners.pop(0)
    distances = {n: dijkstra(map, tl, n) for n in corners}
    tr, bl, br = sorted(distances.items(), key=lambda x: x[1])
    #print('tl', tl, 'tr', tr, 'br', br, 'bl', bl)

    width, height = len(tr[1][1]), len(bl[1][1])
    #print(width, height)

    grid = [[0 for _ in range(width)] for _ in range(height)]

    grid[0] = [x for x in tr[1][1]] 
    for r in range(1, height):
        grid[r][0] = bl[1][1][r] 

    for row in range(1, height):
        for col in range(1, width):
            above = grid[row-1][col]
            left = grid[row][col-1]
            diag = {(grid[row-1][col-1], 1)}
            #print('row', row, 'col', col, 'above', above, 'left', left, 'diag', diag)
            common = map[above] & map[left] - diag
            #print('common', common)
            grid[row][col] = next(iter(common))[0]

    return grid

def solve(data, part):
    map = {}
    nodes = {}
    
    for line in data:
        a, bs = line.split('-')
        a = int(a)
        bs = [int(b) for b in bs.split(',')]

        for b in bs:
            if a not in map:
                map[a] = set()

            if b not in map:
                map[b] = set() 

            map[a].add((b, 1))
            map[b].add((a, 1))

    if part==2:
        grid = populate_grid(map)
        print_grid(grid)
        grid, offset_x, offset_y = align_grid(grid)
        try:
            t = find_in_grid(grid, 2026)
            t = t[0] + offset_x, t[1] + offset_y
            print('t', t)
            return f'{t[0]},{t[1]}' 
        except:
            pass
        
    else:
        corners = {k: p for k, p in map.items() if len(p)==2}
        field = {k: p for k, p in map.items() if len(p)==4}

        for node in field.keys():
            distances = set([dijkstra(map, node, n)[0] for n in corners])

            if len(distances)==1:
                return node