print("Hello, World!")
print("This is a sample Python script.")
for i in range(5):
    print(f"Iteration {i + 1}")
    print("This is a loop iteration.")
    print("End of the loop.")
with open("output.txt", "w") as file:
    file.write("This is a sample output file.\n")
    file.write("It contains some text written by the script.\n")
    file.write("End of the output file.")