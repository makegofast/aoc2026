import copy
import time
import argparse
import importlib

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--day', type=int, required=True)
    parser.add_argument('--ignorefailures', type=bool, default='False')

    return parser.parse_args()

def get_data(filename, part):
    new_set = {'data': [], 'expected': {}}
    data_sets = [copy.deepcopy(new_set)]

    with open(filename, 'r') as fp:

        for line in fp.readlines():
            line = line.strip()

            if line.startswith('# part ') and 'expect' in line:
                match = {int(test.split()[1]): int(test.split()[-1]) for test in line[1:].split(',')}

                if match:
                    if len(data_sets[-1]['data']) > 0:
                        data_sets.append(copy.deepcopy(new_set))
                    data_sets[-1]['expected'] = match
                    continue
            else:
                data_sets[-1]['data'].append(line.strip())

    return data_sets

def solve(day, part, args, test=False):
    token_test = '(Test)' if test else ''
    data_filename = 'test_data.txt' if test else 'data.txt'

    mod = importlib.import_module(f'days.{day}')
    data_sets = get_data(f'days/{day}/{data_filename}', part=part)

    for data_set in [ds for ds in data_sets if part in ds['expected'] or not ds['expected']]:
        start = time.perf_counter()
        ret = mod.solve(data=data_set['data'], part=part)
        end = time.perf_counter()

        emoji = '🤷‍♂️'
        debug = '' 

        expected = data_set['expected'].get(part)
        if expected:
            if ret == expected:
                emoji = '🎅🏻'
            else:
                emoji = '❌'
                distance = expected - ret
                percent = distance/expected * 100
                debug = f'!= {expected} (distance = {distance} ~ {percent:4f}%)'

        print(f'Day {day} Part {part} {token_test} in {round(end - start, 2)} seconds')
        print(f'Data Set: ' + str(data_set['data'])[:50] + '...')
        print(f' {emoji} {ret} {debug}')
        print()

        if emoji == '❌' and args.ignorefailures:
            raise Exception("You done fucked it up, idiot. 💀")

args = parse_args()

solve(day=args.day, part=1, test=True, args=args)
solve(day=args.day, part=1, args=args)
solve(day=args.day, part=2, test=True, args=args)
solve(day=args.day, part=2, args=args)
