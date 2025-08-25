#Error Handling
# Ask user for the input filename
input_filename = input("Enter the name of the car yard file to read/write: ")

try:
    # Step 1: Read original content (if it exists)
    with open(input_filename, 'r') as file:
        content = file.read()
        print('My love for cars is amazingly weird:', content)
except FileNotFoundError:
    print("File not found. Creating a new car yard file...")
    content = ""

# Step 2: Overwrite the file with two cars
try:
    with open(input_filename, 'w') as file:
        file.write("Blue truck \n")
        file.write("Green jeep \n")
    print("I put 2 cars in the car yard!")
except Exception as e:
    print(f"Error writing to file: {e}")

# Step 3: Append emergency vehicles
try:
    with open(input_filename, 'a') as file:
        file.write("Police car \n")
        file.write("Fire truck \n")
        file.write("Ambulance \n")
    print("Added 3 emergency vehicles!")
except Exception as e:
    print(f"Error appending to file: {e}")

# Step 4: Read updated content
try:
    with open(input_filename, 'r') as file:
        content = file.read()
except Exception as e:
    print(f"Error reading updated file: {e}")

# Step 5: Modify descriptions
modified = content.replace("truck", "truck [VEHICLE]")
modified = modified.replace("jeep", "jeep [4x4]")
modified = modified.replace("Police car", "Police car [LIGHTS]")
modified = modified.replace("Fire truck", "Fire truck [FIRE]")
modified = modified.replace("Ambulance", "Ambulance [MEDICAL]")

# Step 6: Write to a new modified file
output_filename = "modified_" + input_filename
try:
    with open(output_filename, 'w', encoding='utf-8') as file:
        file.write(modified)
    print(f"Created '{output_filename}' with text symbols!")
except Exception as e:
    print(f"Error writing modified file: {e}")