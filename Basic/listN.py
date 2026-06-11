marks = [38,40,"Dip",55,69]
print(marks)
print(len(marks))

i = 55
if i in marks:
    print(marks.index(i))
else:
    print("Can't Find: " + i)

lst = [i for i in range(4)]
print(lst)

l = [1,4,2.7,3,5,36,28,4,90,56,74,1]
l.sort()
l.reverse()
print(l.index(1))
print(l.count(1))
l.append(5)
l.insert(1,"Dip")
m = [19,49,50]
l.extend(m)
print(l)