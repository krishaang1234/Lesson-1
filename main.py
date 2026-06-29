file = open("bucket-list.txt", "w")
file.write("1. Getting infinitely rich\n")
file.write("2. Meet Christiano Ronaldo\n")
file.write("3. Create a Roblox game of my own\n")
file.close()

print("Bucket list saved to bucket-list.txt")

file = open("bucket-list.txt", "r")
content = file.read()
print("==== My Bucket List ====")
print(content)
file.close()

file = open("bucket-list.txt", "r")
lines = file.readlines()
print(f"You have {len(lines)} items on your bucket list")
file.close()

file = open("bucket-list.txt", "a")
file.write("4. Travel to Japan and USA\n")
file.write("5. Catch the First Light at the Taj Mahal")
file.close()

print("\nTwo more wishes added")

file = open("bucket-list.txt", "r")
print("==== Updated Bucket List ====")
print(file.read())
file.close()