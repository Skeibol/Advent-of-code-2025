
import time

t0 = time.time()


dial = 50


f = open("input.txt")
data = """L68
L30
R48
L5
R60
L55
L1
L99
R14
L82"""
data = f.read()
data = data.splitlines()
#print(data)
password = 0
for rotation in data:
    if len(rotation) > 3:
        rotation_number = int(rotation[-2:])
        password += int(rotation[1])
    else:
        rotation_number = int(rotation[1:])
        
    rotation_direction = rotation[0]
    
    if rotation_direction == "L":
        rotation_number = -rotation_number
        
        
    if dial + rotation_number < 0:
        if dial != 0:
            password+=1
        dial = 100 + (dial+rotation_number)

    elif dial + rotation_number > 100:
        if dial != 0:
            password+=1
        dial = rotation_number + dial - 100

    elif dial + rotation_number == 100 or dial + rotation_number == 0:
        dial = 0
        password+=1
        #print(f"Ding at {dial}")
    else:
        dial += rotation_number
    #print(dial)
        
# 50 - 68 = -18
t1 = time.time()

total = t1-t0    
print("Answer : " + str(password))
print("Time : " + str(total))

        