Name=["HSP"]
while True:
    print('Enter the name'+str(len(Name)+1))
    name=input()
    #print(len(Name))
    if name=='':
          break
    Name=Name+[name]
print('Names are:')
for name in Name:
    print(name)
print(Name)
#print(len(Name))

