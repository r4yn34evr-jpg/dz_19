def get_age():
    while True:
        try:
            age = int(input('Enter age: '))
            if age < 0:
                print('Please enter a valid age.')
                continue
            return age
        except ValueError:
            print('Invalid Data. Try again.')

def get_citizenship():
    while True:
        citizenship_check = input('Citizenship (y/n): ').strip().lower()

        if citizenship_check in ('y', 'yes'):
            citizenship = True
            return citizenship
        elif citizenship_check in ('n', 'no'):
            citizenship = False
            return citizenship
        else:
            print('Please enter either \'y\' or \'n\'.')

def get_disqualified():
    while True:
        disqualified_check = input('Disqualified (y/n): ').strip().lower()

        if disqualified_check in ('y', 'yes'):
            disqualified = True
            return disqualified
        elif disqualified_check in ('n', 'no'):
            disqualified = False
            return disqualified
        else:
            print('Please enter either \'y\' or \'n\'.')

age = get_age()
citizenship = get_citizenship()
disqualified = get_disqualified()

if age >= 18 and citizenship and not disqualified:
    print('PASS to vote')
else:
    print('FAIL to vote')