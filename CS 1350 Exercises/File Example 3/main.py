file1 = open("myfile.txt", "w")
L = ["This is Delhi \n", "This is Paris \n", "This is London \n", "This is Indiana Tech"]
file1.writelines(L)
file1.close()

file1 = open("myfile.txt", "r")
print("Output of Readlines")
print(file1.read())
print()
file1.close()
  
# Append-adds at last
file1 = open("myfile.txt", "a")  # append mode
file1.write("\nThis is Python Class \n")
file1.close()
   
file1 = open("myfile.txt", "r")
print("Output of Readlines after appending")
print(file1.read())
print()
file1.close()

