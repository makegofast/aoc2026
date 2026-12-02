def solve(data, part):
    if part == 1:
        return solve_part1(data, part)
    else:
        return solve_part2(data, part)

def calc_distance(waypoints, current_pos, next_color):
    steps = 0

    if waypoints.find(next_color, current_pos+1) < 0:
        steps += len(waypoints) - (current_pos+1)
        current_pos = -1

    target_pos = waypoints.index(next_color, current_pos+1)
    distance = target_pos - current_pos
    steps += distance

    return steps

def solve_part2(data, part):
    waypoints = 'roygbv'

    steps = 0
    current_pos = 0
    program = data[0]
    new_program = []

    while len(program):
        options = {c: calc_distance(waypoints, current_pos, c) for c in list(dict.fromkeys(program))}
        farthest = max(options.items(), key=lambda x: x[1])

        #print('options', options, 'farthest', farthest)

        new_program.append(farthest[0])
        steps += farthest[1]
        program = program.replace(farthest[0], '', 1)
        
        current_pos = waypoints.find(farthest[0], current_pos+1)
        if current_pos == -1:
            current_pos = waypoints.index(farthest[0])

    #print(new_program, steps)
    return steps

def solve_part1(data, part):
    waypoints = 'roygbv'

    for program in data:
        #print('program', program)

        current_pos = 0
        steps = 0

        for next_color in program:
                #print(waypoints, 'pos', current_pos, 'next', next_color, 'steps', steps)
                #print(' ' * (current_pos), '^', sep='')

                if waypoints.find(next_color, current_pos+1) < 0:
                     #print('hit end, resetting')
                     steps += len(waypoints) - (current_pos+1)
                     current_pos = -1 

                target_pos = waypoints.index(next_color, current_pos+1)
                distance = target_pos - current_pos
                steps += distance
                #print(f'moving {distance} steps from {current_pos} to {target_pos}')
                current_pos = target_pos

        return steps

    return False 