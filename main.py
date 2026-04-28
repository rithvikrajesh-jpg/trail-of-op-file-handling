file = open("alien.txt", "r")
print(file.read())
file.close()


file = open("alien.txt", "r")
print("\n read in parts \n")
print(file.read(6))
file.close()


file = open("alien.txt", "r")
file.write("Godzilla minus zero releases in 2026")
file.close()


file_read = open("alien.txt", "r")
print("file in read mode")
print(file_read.read())
file_read.close()

file_write = open("alien.txt", "w")
file_write.write("file in write mode")
file_write.write("Hoppers is a 2026 American animated science fiction comedy film[5] produced by Pixar Animation Studios for Walt Disney Pictures. Directed by Daniel Chong and written by Jesse Andrews from a story by Chong and Andrews")
file_write.close()



file_append = open("alien.txt", "a")
file_append.write("file in append mode")
file_append.write("i am doing a try run")
file_append.close()

file1 = open("alien.txt" , "r")
file2 = open("alien1.txt" , "w")

for line in file1:
    if not (line.startswith("alien.txt")):
        print(line)

        file2.write(line)

file1.close()
file2.close()        