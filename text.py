#file reading
with open('car_yard.txt', 'r') as file:
    content = file.read()
    print('My love for cars is amazingly weird:', content)

#file writing
with open('car_yard.txt', 'w') as file:
    file.write("Blue truck \n")
    file.write("Green jeep \n")
print("I put 2 cars in the car yard!")

#append file
with open('car_yard.txt', 'a') as file: 
    file.write("Police car \n")
    file.write("Fire truck \n")
    file.write("Ambulance \n")
print("Added 3 emergency vehicles!")

with open('car_yard.txt', 'r') as file:
    content = file.read()

# Add text descriptions
modified = content.replace("truck", "truck [VEHICLE]")
modified = modified.replace("jeep", "jeep [4x4]")
modified = modified.replace("Police car", "Police car [LIGHTS]")
modified = modified.replace("Fire truck", "Fire truck [FIRE]")
modified = modified.replace("Ambulance", "Ambulance [MEDICAL]")

with open('modified_yard.txt', 'w', encoding='utf-8') as file:
    file.write(modified)

print("Created modified_yard.txt with text symbols!")