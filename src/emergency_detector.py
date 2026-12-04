
# Emergency Detection System

def detect_emergency():
    # Emergency detection inputs
    EN = 1  # North
    ES = 0  # South
    EE = 1  # East
    EW = 0  # West

    # Four-input OR gate
    EM = EN or ES or EE or EW

    # Emergency input dictionary
    emergency = {
        "North": EN,
        "South": ES,
        "East": EE,
        "West": EW
    }

    return int(EM), emergency


# Run independently for testing
if __name__ == "__main__":
    EM, emergency = detect_emergency()

    print("Emergency Detection System")

    for road, value in emergency.items():
        print(road + ":", value)

    print("Emergency Output:", EM)
