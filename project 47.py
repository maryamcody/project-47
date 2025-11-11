f1 = open("file1.txt", "r")
print("File in read mode -")
print(f1.read())
f1.close()


f1 = open("file1.txt","w")


f1.write("File in write mode ...\n")
f1.write("Hi! I am Penguin. I am 1 yr. old\n")
f1.close()

f1 = open("file1.txt","a")
f1.write("This text is appended.\n")
f1.write("Another line added in append mode.\n")
f1.close()

f1_read_after_append = open("file1.txt", 'r')
print("\nFile content after append mode -")
print(f1_read_after_append.read())
f1_read_after_append.close()