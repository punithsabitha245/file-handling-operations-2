# write the file using () function 
with open('file.txt', 'w') as file:
 file.write("Hi iam a penguin and iam 1 year old")
 file.close()

# split the file into words
# write the file using () function 
with open('file.txt', 'r') as file:
 data = file.readlines()
 print("Words in this file are....")
 for line in  data:
  word = line.split()
  print(word)
file.close()