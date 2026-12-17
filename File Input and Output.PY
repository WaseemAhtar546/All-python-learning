#To print specific char from the given file

f = open("PY.learn","r")
data = f.read(17)
print(data)

#Print specific lines from the file
f = open("PY.learn","r")
lines = f.readlines()
print(lines[2])  #Prints the third line from the file
f.close()