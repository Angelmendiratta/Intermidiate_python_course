print("before")

try:
    # print(name)
    7/0
except NameError as n:
    print("This is a NameError.")
    print(n)

except ZeroDivisionError as e:
    print("Oops, Its a dividing issue.")
    print(e)

except:
    print("There was an issue")


def upper_fun(word):
    if len(word)<1:
        raise Exception("The word has to be atleast one letter!")
    else:
        return word.upper()

print(upper_fun("angel"))

print("after")




