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
    #print('900 fayazjanis 99', file=accounts)
    #print(strinput, file=accounts)
 

with open('accounts_ex_class.txt', mode='r') as accounts:
    print(f'{"Account":<10}{"Name":<10}{"Balance":>10}')
    print(f'{"-------":<10}{"----":<10}{"-------":>10}')
    for record in accounts:
        account, name, balance = record.split()
        #if name == "shadha" or float(balance) > 300:
            #print(f'{account:<10}{name:<10}{balance:>10}')
        print(f'{account:<10}{name:<10}{balance:>10}')