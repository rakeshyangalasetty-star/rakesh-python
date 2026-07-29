#  # square of two numbers
# n = [1, 2, 3, 4, 5]
# r = map(lambda x: x**2, n)
# print(list(r))
#

#  Adding 5 to each element to nested list
# nums=[[1,2],[3,4],[5,6]]
# result=list(map(lambda y:list(map(lambda x:x+5,y)),nums))
#  print(result)

# nums=[[2,5],[4,7],[5,6]]
# result=list(map(lambda y:list(map(lambda x:x*2,y)),nums))
# print(result)

# sum of corresponding lists 
# a=[1,2,3,4] 
# b=[10,20,30,40]
# result=list(map(lambda x,y:x+y,a,b))
# print(result)
#
# a=[3,5,7,9]
# b=[2,4,6,8]
# result=list(map(lambda x,y:x*y,a,b))
# print(result)

# import functools import(reduce)
# list=[1,5,8,3]
# result=list(reduce(lambda x:x>x,list))
# print(result)

students=[{"name":"Ravi","score":45},
         {"name":"sneha","score":78},
          {"name":"Kiran","score":60},
          {"name":"Divya","score":92}]
result=students(filter(lambda x:(x>60),students))