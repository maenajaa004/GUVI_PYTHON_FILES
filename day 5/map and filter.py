lst=[1,2,3,4,5,6]
even=list(filter(lambda x:x%2==0,lst))
mul_by_2=list(map(lambda x:x**2,even))
print(mul_by_2)
