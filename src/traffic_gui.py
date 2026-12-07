
import tkinter as tk

from logisim_bridge import load_truth_table
from priority_selector import select_priority_road


# LOAD LOGISIM TRUTH TABLE
try:
    logisim_table = load_truth_table()
    print("Logisim truth table loaded successfully!")
    print("Total combinations:", len(logisim_table))

except (FileNotFoundError, OSError) as error:
    print("Logisim loading error:", error)
    logisim_table = {}


# MAIN WINDOW
root = tk.Tk()
root.title("Priority-Aware Smart Traffic Management")
root.geometry("950x820")
root.minsize(900, 780)
root.configure(bg="#20252b")


# HEADING
title = tk.Label(
    root,
    text="PRIORITY-AWARE SMART TRAFFIC SYSTEM",
    font=("Arial", 21, "bold"),
    bg="#20252b",
    fg="white"
)
title.pack(pady=15)


# TRAFFIC INTERSECTION
canvas = tk.Canvas(
    root,
    width=800,
    height=540,
    bg="#287447",
    highlightthickness=0
)
canvas.pack(pady=10)

canvas.create_rectangle(
    50, 190, 750, 370,
    fill="#40464d",
    outline=""
)

canvas.create_rectangle(
    310, 30, 490, 530,
    fill="#40464d",
    outline=""
)


# ROAD MARKINGS
canvas.create_line(
    50, 280, 310, 280,
    fill="white", dash=(15, 10), width=2
)

canvas.create_line(
    490, 280, 750, 280,
    fill="white", dash=(15, 10), width=2
)

canvas.create_line(
    400, 30, 400, 190,
    fill="white", dash=(15, 10), width=2
)

canvas.create_line(
    400, 370, 400, 530,
    fill="white", dash=(15, 10), width=2
)


# ROAD NAMES
canvas.create_text(
    400, 15, text="NORTH",
    fill="white", font=("Arial", 13, "bold")
)

canvas.create_text(
    400, 520, text="SOUTH",
    fill="white", font=("Arial", 13, "bold")
)

canvas.create_text(
    35, 280, text="WEST",
    fill="white", font=("Arial", 13, "bold")
)

canvas.create_text(
    765, 280, text="EAST",
    fill="white", font=("Arial", 13, "bold")
)


# TRAFFIC LIGHTS
traffic_lights = {}


def draw_traffic_light(x, y, road):

    canvas.create_text(
        x + 20, y - 15,
        text=road.upper(),
        fill="white",
        font=("Arial", 10, "bold")
    )

    canvas.create_rectangle(
        x, y, x + 40, y + 110,
        fill="black",
        outline="white",
        width=2
    )

    red = canvas.create_oval(
        x + 8, y + 8, x + 32, y + 32,
        fill="red",
        outline="white"
    )

    yellow = canvas.create_oval(
        x + 8, y + 41, x + 32, y + 65,
        fill="#333333",
        outline="white"
    )

    green = canvas.create_oval(
        x + 8, y + 74, x + 32, y + 98,
        fill="#333333",
        outline="white"
    )

    traffic_lights[road] = (red, yellow, green)


draw_traffic_light(520, 100, "North")
draw_traffic_light(240, 390, "South")
draw_traffic_light(540, 390, "East")
draw_traffic_light(200, 100, "West")


# STATUS DISPLAY
status = tk.Label(
    root,
    text="SYSTEM READY - ALL SIGNALS RED",
    font=("Arial", 15, "bold"),
    bg="#20252b",
    fg="#00ff99"
)
status.pack(pady=8)

info = tk.Label(
    root,
    text="Click START to begin traffic management",
    font=("Arial", 11),
    bg="#20252b",
    fg="white",
    wraplength=880
)
info.pack(pady=5)


# SIGNAL CONTROL
cycle_running = False


def set_signal_state(selected_road, state):

    for road, lights in traffic_lights.items():

        red, yellow, green = lights

        if road == selected_road:

            canvas.itemconfig(red, fill="#333333")
            canvas.itemconfig(yellow, fill="#333333")
            canvas.itemconfig(green, fill="#333333")

            if state == "GREEN":
                canvas.itemconfig(green, fill="green")

            elif state == "YELLOW":
                canvas.itemconfig(yellow, fill="yellow")

            elif state == "RED":
                canvas.itemconfig(red, fill="red")

        else:

            canvas.itemconfig(red, fill="red")
            canvas.itemconfig(yellow, fill="#333333")
            canvas.itemconfig(green, fill="#333333")


# GET LOGISIM SELECTED ROAD
def get_logisim_selection(traffic, emergency):

    logisim_inputs = (
        str(emergency["North"]),
        str(emergency["South"]),
        str(emergency["East"]),
        str(emergency["West"]),

        format(traffic["North"], "02b"),
        format(traffic["South"], "02b"),
        format(traffic["East"], "02b"),
        format(traffic["West"], "02b")
    )

    print("\nLogisim Inputs:", logisim_inputs)

    result = logisim_table.get(logisim_inputs)

    print("Logisim Result:", result)

    if not result:
        print("Input combination not found in Logisim table.")
        return None

    # Output order:
    # EM, Emergency_Road, Final_Selected_Road,
    # Max_Density, Selected_Road

    selected_code = result[4]

    road_codes = {
        "00": "North",
        "01": "South",
        "10": "East",
        "11": "West"
    }

    selected_road = road_codes.get(selected_code)

    print("Logisim Selected Road:", selected_road)

    return selected_road


# TRAFFIC CYCLE
def update_signals():

    if not cycle_running:
        return

    # Get Python traffic and emergency information
    selected_road, traffic, EM, emergency, reason = (
        select_priority_road()
    )

    # Check whether normal traffic selection can use Logisim
    highest_density = max(traffic.values())

    highest_roads = [
        road
        for road, density in traffic.items()
        if density == highest_density
    ]

    if not EM and len(highest_roads) == 1:

        logisim_road = get_logisim_selection(
            traffic,
            emergency
        )

        if logisim_road is not None:
            selected_road = logisim_road
            reason = "Logisim Density Selection"

    else:

        print("\nLogisim bypassed.")
        print("Reason: Emergency or density tie.")
        print("Python selection:", selected_road)

    # Emergency information
    emergency_roads = [
        road
        for road in traffic
        if emergency[road] == 1
    ]

    info.config(
        text=(
            f"Traffic: {traffic} | "
            f"Emergency Roads: {emergency_roads} | "
            f"Reason: {reason}"
        )
    )

    print("\nGRAPHICAL TRAFFIC SYSTEM")
    print("Selected Road:", selected_road)
    print("Reason:", reason)

    # GREEN PHASE
    set_signal_state(selected_road, "GREEN")

    if EM:

        status.config(
            text=(
                f"EMERGENCY VEHICLE - "
                f"{selected_road.upper()} ROAD GREEN"
            ),
            fg="#00ff99"
        )

    else:

        status.config(
            text=(
                f"{selected_road.upper()} - "
                f"HIGHEST TRAFFIC DENSITY | GREEN"
            ),
            fg="#00ff99"
        )

    root.after(
        5000,
        lambda: yellow_phase(selected_road)
    )


# YELLOW PHASE
def yellow_phase(selected_road):

    if not cycle_running:
        return

    set_signal_state(selected_road, "YELLOW")

    status.config(
        text=f"{selected_road.upper()} - YELLOW",
        fg="yellow"
    )

    root.after(
        2000,
        lambda: red_phase(selected_road)
    )


# RED PHASE
def red_phase(selected_road):

    if not cycle_running:
        return

    set_signal_state(selected_road, "RED")

    status.config(
        text=f"{selected_road.upper()} - RED",
        fg="white"
    )

    root.after(1000, update_signals)


# START SYSTEM
def start_traffic():

    global cycle_running

    if cycle_running:
        return

    cycle_running = True

    start_button.config(state="disabled")
    stop_button.config(state="normal")

    update_signals()


# STOP SYSTEM
def stop_traffic():

    global cycle_running

    cycle_running = False

    for road in traffic_lights:
        set_signal_state(road, "RED")

    status.config(
        text="SYSTEM STOPPED - ALL SIGNALS RED",
        fg="white"
    )

    start_button.config(state="normal")
    stop_button.config(state="disabled")


# BUTTONS
button_frame = tk.Frame(
    root,
    bg="#20252b"
)
button_frame.pack(pady=12)

start_button = tk.Button(
    button_frame,
    text="START TRAFFIC SYSTEM",
    font=("Arial", 13, "bold"),
    bg="#008cba",
    fg="white",
    command=start_traffic,
    padx=15,
    pady=8,
    cursor="hand2"
)
start_button.pack(side="left", padx=10)

stop_button = tk.Button(
    button_frame,
    text="STOP SYSTEM",
    font=("Arial", 13, "bold"),
    bg="#c0392b",
    fg="white",
    command=stop_traffic,
    padx=15,
    pady=8,
    cursor="hand2",
    state="disabled"
)
stop_button.pack(side="left", padx=10)


# CLOSE WINDOW
def close_application():

    global cycle_running

    cycle_running = False
    root.destroy()


root.protocol(
    "WM_DELETE_WINDOW",
    close_application
)


# START APPLICATION
root.mainloop()
