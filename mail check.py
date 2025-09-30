import re

email= input('Enter your email: ')
lenght = len(email)
format = re.search(r"\w*@*\.*",email)
if format.span()[1]==lenght:
    print('OK')
else:
    print('WRONG')

