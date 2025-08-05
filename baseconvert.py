a=int(input('Initial base '))
b=int(input('Final base '))
n1=input(f'Enter number in base {a}: ')
d=0
p=0
for i in n1[::-1]:
    d+=int(i)*(a**p)
    p+=1
n2= ''
flag=0
while flag==0:
    if d%b>9:
        n2+=chr(d%b +55)
        d//=b
    else:
        n2+=str(d%b)
        d//=b
    if d==0:
        n2+='1'
        flag+=1
if b==2:
    print(n2[::-1])
else:
    print(n2[::-1][1::])