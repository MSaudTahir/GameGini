import os

user_input = ''

if len(os.sys.argv) > 1:
    print(' '.join(os.sys.argv[1:]))
    user_input = ' '.join(os.sys.argv[1:])

with open(r'C:\Users\Moaz Tahir\Documents\GitHub\GameGini\gini_codes\fyp2_mid\input.txt', 'w') as f:
    f.write(user_input)
    f.close()