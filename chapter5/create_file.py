#Works only when the file doesnt exist
# file = open("cheese.txt", "x")

# file.write("X marks the spot")

# file.close()


#overwrite

# file = open("cheese.txt", "w")

# file.write("For the w!")

# file.close()


#append
'''
file = open("cheese.txt", "a")

file.write("A+ work!")

file.close()
'''


import sys

file_name = sys.argv[1]

print(file_name)