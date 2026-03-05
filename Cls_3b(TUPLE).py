#class 3
cars = ("camry","corolla") #definig tuple item
#workaround by converting tuple to list
carlist = list(cars)
carlist.append("accord")
#print(carlist)

#adding tuple to tuple
another_cars = ("civic","rav4")
cars += another_cars
print(cars)