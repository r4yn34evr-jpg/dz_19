while True:
    try:
        age = int(input('Enter age: '))
        if age < 0:
            print('Please enter a valid age.')
            continue
        break
    except ValueError:
        print('Invalid Data. Try again.')

while True:
    citizenship_check = input('Citizenship (y/n): ').strip().lower()

    if citizenship_check in ('y', 'yes'):
        citizenship = True
        break
    elif citizenship_check in ('n', 'no'):
        citizenship = False
        break
    else:
        print('Please enter either \'y\' or \'n\'.')

while True:
    disqualified_check = input('Disqualified (y/n): ').strip().lower()

    if disqualified_check == 'y' or disqualified_check == 'yes':
        disqualified = True
        break
    elif disqualified_check == 'n' or disqualified_check == 'no':
        disqualified = False
        break
    else:
        print('Please enter either \'y\' or \'n\'.')

if age >= 18 and citizenship and not disqualified:
    print('PASS to vote')
else:
    print('FAIL to vote')