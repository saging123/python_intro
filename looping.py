
# for (int i = 0; i < 10; i++){
#     print(i)
# }

for i  in range(0,10):
    print(i)

print("Increment By two")
# increment by N -- 2
for i in range(0,10,2):
    print(i)

print("Nested")
# nested
for i in range(0,5):
    for j in range(0,i):
        print(f" i = {i}; j = {j}")

print("Loop through List")
# loop list
names = ["James","Joel","Jocel","Jherf","Jagonio","John"]
for name in names:
    print(name)


# searching
item = "Joel"
for name in names:
    print(f"Checking {name} ...")
    if name == item:
        print(f"{item} was Found!")
        break
