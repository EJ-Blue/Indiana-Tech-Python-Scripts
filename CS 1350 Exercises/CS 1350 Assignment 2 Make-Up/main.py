inputlist = [[-1,1,2,-1,3],[3,4,-5]]
print(inputlist)

newinputlist1 = [[x**2 for x in sublst if x > 0]for sublst in inputlist]
print(newinputlist1)

newinputlist2 = list(map(lambda l: list(map(lambda n: n ** 2, filter(lambda n: n > 0, l))), inputlist))

# with list comprehension
#poslst2 = list(map(lambda l: list(map(lambda n: n ** 2, [n for n in l if n > 0])), lst))
print(newinputlist2)
