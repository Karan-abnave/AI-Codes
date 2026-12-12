# Simple Reflex Agent - Vacuum Cleaner World

rooms = {}

for room in ["A", "B"]:
    status = input("Enter status of Room " + room + " (Dirty/Clean): ").strip().capitalize()

    while status not in ["Dirty", "Clean"]:
        print("Please enter only Dirty or Clean.")
        status = input("Enter status of Room " + room + " (Dirty/Clean): ").strip().capitalize()

    rooms[room] = status

print("\nInitial Environment:", rooms)

location = "A"
movements = 0
rooms_cleaned = 0

# Agent performs 6 steps
for step in range(1, 7):

    print("\nStep:", step)
    print("Current Location:", location)
    print("Room Status:", rooms[location])

    if rooms[location] == "Dirty":
        rooms[location] = "Clean"
        rooms_cleaned += 1
        action = "SUCK"

    else:
        if location == "A":
            location = "B"
            action = "MOVE RIGHT"
        else:
            location = "A"
            action = "MOVE LEFT"

        movements += 1

    print("Action:", action)

print("\nFinal Environment:", rooms)
print("Rooms Cleaned:", rooms_cleaned)
print("Total Movements:", movements)

if all(status == "Clean" for status in rooms.values()):
    print("Performance: Successful")
else:
    print("Performance: Unsuccessful")