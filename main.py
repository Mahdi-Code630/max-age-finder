ages = []

age =int(input("please enter your age :"))

while age != -1:
    ages.append(age)
    age =int(input("please enter your age :"))
   
if ages:
    print("the maximom age is : " ,max(ages))
else:
    print("not ages entered!")