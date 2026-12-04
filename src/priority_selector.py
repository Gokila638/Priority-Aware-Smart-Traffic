
from pathlib import Path
from emergency_detector import detect_emergency
from traffic_density import detect_traffic_density


def select_priority_road():

    # Counter file paths
    project_folder = Path(__file__).parent.parent

    counter_file = project_folder / "tie_counter.txt"
    emergency_counter_file = project_folder / "emergency_counter.txt"

    # Read counters
    tie_counter = int(counter_file.read_text().strip())
    emergency_counter = int(emergency_counter_file.read_text().strip())

    # Get traffic and emergency information
    traffic = detect_traffic_density()
    EM, emergency = detect_emergency()

    if EM:

        emergency_roads = [
            road for road in traffic
            if emergency[road] == 1
        ]

        selected_road = emergency_roads[
            emergency_counter % len(emergency_roads)
        ]

        emergency_counter += 1
        emergency_counter_file.write_text(str(emergency_counter))

        reason = "Emergency Priority"

    else:

        highest = max(traffic.values())

        highest_roads = [
            road for road, density in traffic.items()
            if density == highest
        ]

        selected_road = highest_roads[
            tie_counter % len(highest_roads)
        ]

        tie_counter += 1
        counter_file.write_text(str(tie_counter))

        reason = "Highest Traffic Density"

    return selected_road, traffic, EM, emergency, reason


# Run independently for testing
if __name__ == "__main__":

    selected_road, traffic, EM, emergency, reason = select_priority_road()

    print("\nPRIORITY-AWARE TRAFFIC SYSTEM")
    print("Emergency Detected:", int(EM))
    print("Traffic Density:", traffic)
    print("Emergency Roads:", [
        road for road in traffic if emergency[road] == 1
    ])
    print("Selected Road:", selected_road)
    print("Reason:", reason)
