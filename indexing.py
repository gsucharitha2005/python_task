data=[(1.5, 2.75, 3.25, 4.0,["car", "bike", "bus",("math","Science","english"),{100:"Hundred",200:"TwoHundred"},9.99],{"circle","square","triangle"},[0o555,0o22,0b10110,5.67,"0xface"],10.1,20.20)]

print(data[0][1])
print(data[0][4][3][1][0])
print(data[0][6][4])
num=data[0][6][4]
print(type(num))

integer=int(num,16)
print(integer)
print(type(integer))

octal=oct(integer)
print(octal)
print(type(octal))
print(data[-1][-5][-5])
print(data[-1][-5][-3][-2])
print(data[-1][-2])


name="AI2025MachineLearning"
print(name[-9:-19:-1])
s = "A1B2C3D4E5F6G7H8"
print(s[1::2])
s = "Start123Middle456End789Finish"
print(s[25:5:-4])