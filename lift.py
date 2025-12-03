# #In a smart building lift system, the lift is currently at floor 5. A person presses
# floor 3. Write a program to decide and display whether the lift should go up, go
# down, or stay at current floor.
curr_floor = 5
desig_floor = 3


if desig_floor > curr_floor:
    direction = "up"
elif desig_floor < curr_floor:
    direction = "down"
else:
    direction = "stay"


print(f"The lift should go {direction}.")   