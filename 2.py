total=0
for num in range(2,101,1): #range含下限不含上限，这个算下来是5049
        #(第三个是步长)，识别优先级231，默认011 #原始num随意，0不用申明
    print(num)
    total=total+num
print(total)
