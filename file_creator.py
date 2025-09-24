# Assign sample values directly
name = "Shukrullah Saifi"
color = "Blue"

# Create and write to the file
with open('example.txt', 'w') as file:
    file.write(f"{name} created this file\n")
    file.write(f"Their favorite color is {color}")

