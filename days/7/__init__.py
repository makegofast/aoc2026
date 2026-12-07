import matplotlib.pyplot as plt

def get_inst(label):
    global instructions, stack

    try:
        return label, instructions[label]
    except:
        print(f"couldn't find {label} in {instructions}")
        print(stack)
        raise(Exception())

def process_stack():
    global stack, mem

    label, inst = stack[0][0], stack[0][1].split()

    print(f'processing {label}: {inst}')

    if inst[0] == 'at':
        mem[label] = [int(v) for v in inst[1].split(',')]
        stack.pop(0)
    elif inst[0] == 'between':
        a = inst[1]
        b = inst[3]

        if a in mem and b in mem:
            a = mem[a]
            b = mem[b]
            mem[label] = int((a[0] + b[0])/2), int((a[1]+b[1])/2)
            stack.pop(0)
        else:
            stack.insert(0, get_inst(inst[1]))
            stack.insert(0, get_inst(inst[3]))
    elif inst[1] == 'from':
        target = inst[2]
        if target in mem:
            a = mem[target]
            b = [int(v) for v in inst[0].split(',')]
            mem[label] = a[0]+b[0], a[1]+b[1]
            stack.pop(0)
        else:
            stack.insert(0, get_inst(inst[2]))
    else:
        raise(Exception(f'unknown instruction {inst} for {label}'))

def solve(data, part):
    global instructions, stack, mem

    instructions = {}
    stack = []
    mem = {}

    for d in data:
        label, args = d.split(' is ')
        instructions[label] = args

    stack.insert(0, get_inst('SHOVEL'))

    while len(stack):
        process_stack()

    if part==1:
        return mem['SHOVEL']
    else:
        unused = [l + ' ' + instructions[l] for l, i in instructions.items() if l not in mem]
        print('\n'.join(unused))

        x = [int(v.split(',')[0]) for v in unused]
        y = [int(v.split(',')[1]) for v in unused]

        import matplotlib.pyplot as plt
        from matplotlib.ticker import FuncFormatter

        fig, ax = plt.subplots(figsize=(8, 6))

        ax.scatter(x, y, color='blue', s=2)

        #shovel = mem['SHOVEL']
        #ax.scatter(shovel[0], shovel[1], color='red', s=50)

        # Enable the 2D grid
        ax.grid(True, linestyle='--', alpha=0.7)

        # Option A: Turn off scientific notation completely
        ax.ticklabel_format(style='plain', axis='both')

        # Option B (Recommended): Format large numbers with commas for readability
        comma_formatter = FuncFormatter(lambda val, pos: f'{int(val):,}')
        ax.xaxis.set_major_formatter(comma_formatter)
        ax.yaxis.set_major_formatter(comma_formatter)

        plt.tight_layout()
        plt.show()