import sys

total = 1  # Initialize total before using it

del(sys.argv[0])
#python chapter5/command_line_arg.py 2 3 4

for argument in sys.argv :  # skip script name
    try:
        number = float(argument)
        total *= number
    except Exception as e:
        print(e)
        print("Only numbers can be provided.")
        sys.exit(1)

print(total)
