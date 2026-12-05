"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


# Set the player's starting room.
current_room = "Great Hall"

# Create the gameplay loop.
while True:
    print("\nYou are currently in the", current_room)

    # Ask the player for a command.
    command = input(
        "Enter a direction (north, south, east, west) or exit: "
    ).strip().lower()

    # Check whether the player wants to exit.
    if command == "exit":
        print("Thanks for playing!")
        break

    # Check for an invalid command.
    elif command not in ["north", "south", "east", "west"]:
        print("Invalid command. Please enter a direction or exit.")

    # Check whether the requested direction is available.
    elif command in rooms[current_room]:
        current_room = rooms[current_room][command]
        print("You moved to the", current_room)

    # Handle an invalid direction.
    else:
        print("You cannot go that way!")

# Test the program after saving.
