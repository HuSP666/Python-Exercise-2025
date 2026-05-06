import time
print('qingshuruliebiao,yongdouhaogekai')
gg=input()
a=len(gg)
b=0
while b<a-1:
    c=gg[b]
    print(c,end='')   ###默认end='/n'换行###
    b=b+1
while b==a-1:
    c='and'+gg[b]+'.'
    print(c)
    break
time.sleep(5)
    

