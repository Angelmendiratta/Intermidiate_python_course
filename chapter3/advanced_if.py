age = 18
height = 110

if age >=8 and height >= 135:
    print("You can ride a ride!")

if age >= 17 or height >= 160:
    print("You can ride a Super-ride!")

if height < 120:
    print("You can't ride any ride..")

elif height < 135:
    print("You can ride level-1 ride!")
elif height > 200:
    print("You can ride any ride at the park!")
else:
    print("Too tall!")