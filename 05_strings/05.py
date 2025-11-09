#strings are NOT MUTABLE (CHANGEABLE)
#BUT LIST AREC CHANGEABLE
# I.E
a='harry'
print(a[0])
# a[0]='t'
# print(a[0]) # it gives error beacuse it is not changeable

b=["harry",'lala',5,7,6,"titu"]
b[0]="nana" 
print(b[0])  # it is changeable because it is mutable 
