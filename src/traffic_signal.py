
# Traffic Signal Output Circuit

import time
from priority_selector import selected_road
from emergency_detector import detect_emergency

# Get emergency information
EM, emergency = detect_emergency()

roads = ["North", "South", "East", "West"]

# Signal combinations
signal_states = {
    "RED": (1, 0, 0),
    "YELLOW": (0, 1, 0),
    "GREEN": (0, 0, 1)
}


def display_signals(active_road, state):
    R, Y, G = signal_states[state]

    for road in roads:
        if road == active_road:
            print(road, "R:", R, "Y:", Y, "G:", G)
        else:
            print(road, "R: 1 Y: 0 G: 0")


print("\nTRAFFIC SIGNAL OUTPUT")
print("Selected Road:", selected_road)

if EM:
    # Serve only the selected emergency road
    print("\nEMERGENCY PRIORITY MODE")

    print("\nSelected Emergency Road:", selected_road)
    display_signals(selected_road, "GREEN")

    print("\nWaiting for emergency clearance...")
    input("Press Enter when the emergency is cleared: ")

    print("\nEmergency Cleared:", selected_road)

    # Yellow transition
    print("\nYellow Transition:", selected_road)
    display_signals(selected_road, "YELLOW")
    time.sleep(2)

    # Red transition
    print("\nRed Transition:", selected_road)
    display_signals(selected_road, "RED")

    print("\nOther emergency roads will be considered in the next run.")

else:
    # Normal four-road traffic cycle
    print("\nNORMAL TRAFFIC MODE")

    start_index = roads.index(selected_road)
    signal_order = roads[start_index:] + roads[:start_index]

    for road in signal_order:
        print("\nCurrent Green Road:", road)

        display_signals(road, "GREEN")
        time.sleep(5)

        print("\nYellow Transition:", road)
        display_signals(road, "YELLOW")
        time.sleep(2)

        print("\nRed Transition:", road)
        display_signals(road, "RED")

print("\nTRAFFIC SIGNAL CYCLE COMPLETED")
