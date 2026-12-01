#Type conversion
print("Type conversion")
print("1.implicit type conversion")
n1 = 10
n2 = 5.25
n3 = n1+n2
print(n3)
print(type(n1),type(n2),type(n3))

print('------------------------------------------------------------------')
print("2.Explicit type coversion")
a,b = 10,4
c = a / b
print(c)
print(int(c))#converting into integer

#conversions
num = 100
print(type(num),num)
float_val=(float(num))
str_val=(str(num))
bool_val=(bool(num))
print(float_val)
print(str_val)
print(bool_val)

#float to int
val = 4.56
print(val,type(val))
int_val = int(val)
print(int_val,type(int_val))
str_val = str(val)
print(str_val)

#string type integer value ot int,float,bool,list,tuple,and set type
s = "434343"
print(s,type(s))
print(int(s))
print(float(s))
print(bool(s))
print(list(s))
print(tuple(s))
print(set(s))
print(str(s))


#string type string value ot list,tuple,and set type
s = "codenan"
a = ""
print(s,type(s))
print(list(s))
print(tuple(s))
print(set(s))
print(str(s))
print(bool(a))
print(bool(s))

