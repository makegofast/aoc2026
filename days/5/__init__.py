from itertools import product 

def handle_button_press(display, button):
    button = button[1:-1]

    before = display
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

    print(f'handle_button_press {before} {button} -> {display}')

    if display == '':
        display = 0 

    return str(display)

def solve(data, part):
    buttons = data[0].split(' ')
    print(buttons)

    results = {}

    combinations = [
        combo
        for length in range(1,4)
        for combo in product(buttons, repeat=length)
    ]

    combinations.insert(0, '[]')

    for combination in combinations:
        print(combination)
        display = '0'
        for button in combination:
            display = handle_button_press(display, button)

        if display not in results:
            results[display] = combination
    
    for d, r in sorted(results.items()):
        print(d, r)

    return sum([int(k) for k in results.keys()])