def solve(data, part):
    seed = data[0].split(': ')[1]
    password_start = int(data[1].split(': ')[1])
    password_len = int(data[2].split(': ')[1])

    if part == 2:
        password_start = password_start + 100000000000000

    pass_password_word = seed

    n = 0
    trim = 0

    while len(pass_password_word)+trim < (password_start + password_len):
        n = n + 1
        print(f'n: {n} trim: {trim}')
        print(pass_password_word)

        if n % 1000 == 0:
            print(f'step {n}')

        pass_password_word = pass_password_word + pass_password_word[n-1-trim: n-1+n-trim][::-1]

        #pass_password_word = pass_password_word[n-2:]
        #trim += n

        print(pass_password_word)

    pass_password_word = pass_password_word[password_start-1-trim: password_start+password_len-1-trim] 

    print(f'pass password word: {pass_password_word}')
    return pass_password_word


