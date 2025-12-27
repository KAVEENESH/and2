def a(n):
    c=0
    if (n&(~(n&(n-1)))):
        while n>1:
            n>>=1
            c+=1
        if (c%2==0):
            return True
        else:
            return False
n=int(input('enter:'))
if a(n):
    print('power of 4')
else:
    print('not power of 4')