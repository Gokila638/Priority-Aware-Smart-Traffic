
# Traffic Density Detection

def detect_traffic_density():

    # North road = 1
    N1 = 0
    N0 = 1

    # South road = 2
    S1 = 1
    S0 = 1

    # East road = 3
    E1 = 1
    E0 = 0

    # West road = 1
    W1 = 0
    W0 = 1

    # Convert binary inputs into decimal values
    North = N1 * 2 + N0
    South = S1 * 2 + S0
    East = E1 * 2 + E0
    West = W1 * 2 + W0

    traffic = {
        "North": North,
        "South": South,
        "East": East,
        "West": West
    }

    return traffic


if __name__ == "__main__":

    traffic = detect_traffic_density()

    print("TRAFFIC DENSITY")

    for road, density in traffic.items():
        print(road + ":", density)
