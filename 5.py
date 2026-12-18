f = open("story.txt", "w")
f.write("The sun is shining.\n")
f.write("Python is easy.\n")
f.write("This is a story.\n")
f.write("Hello everyone.\n")
f.write("Today is Monday.\n")
f.close()

count = 0

f = open("story.txt", "r")

for line in f:
    if line[0] != 'T':
        count = count + 1

f.close()

print("Count:", count)