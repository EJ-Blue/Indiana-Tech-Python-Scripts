def adict():
    dictionary = {}
    while True:
        key = input("Make a key (or type 'done'):")
        if key.lower() == 'done':
            break
        value = input("Enter a value: ")
        dictionary[key] = value
    return dictionary
    
mydict = adict()
print(mydict) 
