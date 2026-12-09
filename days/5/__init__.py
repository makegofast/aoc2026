from itertools import product 

def handle_button_press(display, button, limit=None):
    button = button[1:-1]

    start = display

    if button == '':
        pass 
    if button.startswith('*'):
        display = int(display) * int(button[1:])
    elif button.startswith('/'):
        display = int(display) // int(button[1:]) 
    elif '->' in button:
        a, b = button.split('->')
        display = display.replace(a, b)
    elif button == 'oct':
        display = format(int(display), 'o')
    elif button == 'bksp':
        display = display[0:-1]
    else:
        if display == '0':
            display = button
        else:
            display = display + button

    if display == '':
        display = '0' 

    if limit and int(display) > int(limit):
        display = start

    return str(display)

def run_combination(display, combination, limit=None, stop_at=None):
    for button in combination:
        display = handle_button_press(display, button, limit=limit)

        if stop_at and display==str(stop_at):
            return display

    return display

def find_combination(target, combinations):
    display = '0'

    while True:
        for combonation in combinations:
            display = run_combination(display, combonation, stop_at=target, limit=9999)

            if display == target:
                return display
        
def solve(data, part):
    buttons = data[0].split(' ')

    results = {}

    combinations = [
        combo
        for length in range(1,4)
        for combo in product(buttons, repeat=length)
    ]

    combinations.insert(0, '[]')

    if part == 1:
        for combination in combinations:
            display = run_combination('0', combination)

            if display not in results:
                results[display] = combination
        
        for d, r in sorted(results.items()):
            print(d, r)
    else:
        for target in range(0, 10000):
            print(f'testing for {target}')

            display = find_combination(target, combinations)

            if display and str(display) == str(target):
                print(f'found combination for {target}')
                results[display] = combination

        print(results)

    return sum([int(k) for k in results.keys()])