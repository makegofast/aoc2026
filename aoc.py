import time
import argparse
import importlib

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--day', type=int, required=True)

    return parser.parse_args()

def get_data(filename, part):
    expected = None
    data = []

    with open(filename, 'r') as fp:
        for line in fp.readlines():
            line = line.strip()

            if line.startswith('# part ') and 'expect' in line:
                line = line.split()
                if int(line[2]) == part:
                    expected = int(line[4])

                continue

            data.append(line)

    return data, expected

def solve(day, part, test=False):
    token_test = '(Test)' if test else ''
    data_filename = 'test_data.txt' if test else 'data.txt'

    mod = importlib.import_module(f'days.{day}')
    data, expected = get_data(f'days/{day}/{data_filename}', part=part)
    start = time.perf_counter()
    ret = mod.solve(data=data, part=part)
    end = time.perf_counter()

    emoji = '🤷‍♂️'
    debug = '' 

    if expected:
        if ret == expected:
            emoji = '🎅🏻'
        else:
            emoji = '❌'
            distance = expected - ret
            percent = distance/expected * 100
            debug = f'!= {expected} (distance = {distance} ~ {percent:4f}%)'

    print(f'Day {day} Part {part} {token_test} in {round(end - start, 2)} seconds')
    print(f' {emoji} {ret} {debug}')
    print()

args = parse_args()

solve(day=args.day, part=1, test=True)
solve(day=args.day, part=1)
solve(day=args.day, part=2, test=True)
solve(day=args.day, part=2)
