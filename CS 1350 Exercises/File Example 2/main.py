'''
Update-File-Examples
'''
#How to write in File 
#strinput = input("input string = ")
with open('accounts_ex_class.txt', mode='w') as accounts:
    accounts.write('100 Jones 24.98\n')
    accounts.write('200 Doe 345.67\n')
    accounts.write('300 White 0.00\n')
    accounts.write('400 Stone -42.16\n')
    accounts.write('500 Rich 224.62\n')
    print('600 Jones 24.98', file=accounts)
    print('700 shadha 24', file=accounts)
    #print(strinput, file=accounts)
 

with open('accounts_ex_class.txt', mode='r') as accounts:
    print(f'{"Account":<10}{"Name":<10}{"Balance":>10}')
    print(f'{"-------":<10}{"----":<10}{"-------":>10}')
    for record in accounts:
        account, name, balance = record.split()
        #if name == "shadha" or float(balance) > 300:
            #print(f'{account:<10}{name:<10}{balance:>10}')
        print(f'{account:<10}{name:<10}{balance:>10}')
accounts = open('accounts_ex_class.txt', 'r')
temp_file = open('temp_file.txt', 'w')

with accounts, temp_file:
    for record in accounts:
        account, name, balance = record.split()
        if account != '300':
            temp_file.write(record)
        else:
            new_record = ' '.join([account, 'NewRecord', '100.0'])
            temp_file.write(new_record + '\n')
      
import os
os.remove('accounts_ex_class.txt')
os.rename('temp_file.txt', 'accounts_ex_class.txt')

with open('accounts_ex_class.txt', mode='r') as accounts:
    print(f'{"Account":<10}{"Name":<10}{"Balance":>10}')
    print(f'{"-------":<10}{"----":<10}{"-------":>10}')
    for i in accounts:
        account, name, balance = i.split()
        print(f'{account:<10}{name:<10}{balance:>10}')