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
    current_tag = None

    with open(filename, 'r') as fp:
        data_sets = []
        data_set = {'data': [], 'expect': None}

        for line in fp.readlines():
            line = line.strip()

            if line.startswith('# part ') and 'expect' in line:
                line = line.split()

                if int(line[2]) != part:
                    continue

                if len(data_set['data']):
                    data_sets.append(data_set)
                    data_set = {'data': [], 'expect': None}

                data_set['expected'] = int(line[4])
            else:
                data_set['data'].append(line)

        data_sets.append(data_set)

    return data_sets

def solve(day, part, test=False):
    token_test = '(Test)' if test else ''
    data_filename = 'test_data.txt' if test else 'data.txt'

    mod = importlib.import_module(f'days.{day}')
    data_sets = get_data(f'days/{day}/{data_filename}', part=part)

    for data_set in data_sets:
        print(data_set)
        start = time.perf_counter()
        ret = mod.solve(data=data_set['data'], part=part)
        end = time.perf_counter()

        emoji = '🤷‍♂️'
        debug = '' 

        if 'expected' in data_set:
            if ret == data_set['expected']:
                emoji = '🎅🏻'
            else:
                emoji = '❌'
                distance = data_set['expected'] - ret
                percent = distance/data_set['expected'] * 100
                debug = f'!= {data_set["expected"]} (distance = {distance} ~ {percent:4f}%)'

        print(f'Day {day} Part {part} {token_test} in {round(end - start, 2)} seconds')
        print(f' {emoji} {ret} {debug}')
        print()

        if emoji == '❌':
            raise Exception("You done fucked it up, idiot. 💀")

args = parse_args()

solve(day=args.day, part=1, test=True)
solve(day=args.day, part=1)
solve(day=args.day, part=2, test=True)
solve(day=args.day, part=2)
