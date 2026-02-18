age = 20

if age <= 19:
    print("You are a teenager")
else:
    print("You are not teen anymore")

scale = 3
# multiple if elif
if scale == 5:
    print("Very Good")
elif scale == 4:
    print("Good")
elif scale == 3:
    print("Average")
elif scale == 2:
    print("Acceptable")
else:
    print("Needs improvement")

# multiple conditions
value = 90
equivalent = ""
if value >= 99 and value <= 100:
    equivalent = "A+"
elif value >= 96 and value <= 98:
    equivalent = "A"
elif value >= 93 and value <= 95:
    equivalent = "A-"
elif value >= 90 and value <= 92:
    equivalent = "B+"
elif value >= 87 and value <= 89:
    equivalent = "B"
elif value >= 84 and value <= 86:
    equivalent = "B-"
else:
    equivalent = "C"

print(f"Your grade  {value} is {equivalent}")