# tup = (1,2,3)
# print(tup,type(tup))

countries = ("Spain", "Italy", "France","India","England")
temp = list(countries)
temp.append("Russia")
temp.pop(3)
temp[2]="Finland"
countries = tuple(temp)
print(countries)

