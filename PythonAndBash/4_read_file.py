# Run 3_write_file.py first so notes.txt exists.
file = open("notes.txt", "r")
content = file.read()
file.close()

print(content)
