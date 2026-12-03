x = {'Codingal':2, 'is':2, 'best':2, 'for':2, 'Coding': 1}
print("The original dictionary: " + str(x))

y = 2
z = 0
for i in x:
    if x[i] == y:
        z = z+1

print("Frequency of " +str(y) + " is : " +str(z))
