'''
lst=[1,2,3,4,5]
target=4
if target in lst:
    print('target found')
else:
    print('target not found')
'''
'''
num=int(input('enter a number'))
fact=1
for i in range(1,num+1):
    fact*=i
print(fact)
'''
'''
def chk_pali(n):
    if n==n[::-1]:
        print('palindrome')
    else:
        print('not palindrome')
str=input('enter a string:')
chk_pali(str)
'''
'''
str='banana'
count=str.count('a')
print(count)
'''

lst=[1,2,3,4,5,6]
even=list(filter(lambda x:x%2==0,lst))
squares=list(map(lambda x:x**2,even))
print(sum(squares))


























         
