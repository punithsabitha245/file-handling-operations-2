outputFile = open('duplicate.txt', "w")

# reading the input file
inputFile = open('duplicate.txt', "r")

# holds lines already seen
lines_seen_so_far = set()
print("Eliminating duplicate lines....")
for line in inputFile:
    if line not in lines_seen_so_far:
        # write unique lines in output file
        outputFile.write(line)
        # adds unique lines to lines_seen_so_far
        lines_seen_so_far.add(line)

# closing the file
inputFile.close()
outputFile.close()
