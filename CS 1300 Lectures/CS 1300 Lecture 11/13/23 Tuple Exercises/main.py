st_tp = ()
print(st_tp)
print(len(st_tp))
st_tp = 'John', 'Green', 3.3
print(st_tp)
print(len(st_tp))

another_st_tp = ('Mary', 'Red', 3.3)
print(another_st_tp)

a_single_tuple = ('red',)
print(len(a_single_tuple))

time_tuple = (9, 16, 1)
print(time_tuple)
print(time_tuple[0]*3600 + time_tuple[1] * 60 + time_tuple[2])

tuple1 = (10, 20, 30)
tuple2 = tuple1
print(tuple2)
tuple1 += (40, 50)
print(tuple1)
print(tuple2)

numbers = [1,2,3,4,5]
numbers += (6,7)
print(numbers)

student_tuple = (1,2,[4])
print(student_tuple)
student_tuple[2][0] = 3
print(student_tuple)



