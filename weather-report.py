city=input("Enter your city name")
temp=float(input("Enter the temperature in celcius"))
if(temp>35):
    print("Warning, its very hot today")
if(temp>25):
    print("Great day to go outside")
else:
    print("Grab a jacket before going outside")
import datetime
import calendar
now=datetime.datetime.now()
print(city)
print(now)
print(calendar.calendar(now.year))

