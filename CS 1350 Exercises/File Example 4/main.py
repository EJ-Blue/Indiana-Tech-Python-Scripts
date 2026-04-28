with open('accounts_ex_class.txt', mode='w') as accounts:
    accounts.write('100 Jones 24.98\n')
    accounts.write('200 Doe 345.67\n')
    accounts.write('300 White 0.00\n')
    accounts.write('400 Stone 42.16\n')
    accounts.write('500 Rich 224.62\n')
    print('600 Jones 24.98', file=accounts)
    print('700 shadha 24', file=accounts)
    
f = open("accounts_ex_class.txt", "r")
#for i in range(7):
l=f.readlines()
print("Using f.readlines = \n",l,"\nThe seventh line in the file = ",l[6])

print("All the lines in the file:")
f.seek(0)
for i in range(7):
    l=f.readline()
    print(l)
print("Using f.seek(0)")
for i in range(7):
    f.seek(0)
    l=f.readline()
    print(l)
