
# Priority-Aware Smart Traffic Management System

## Project Overview

The Priority-Aware Smart Traffic Management System is a Python-based traffic simulation that uses Digital Electronics concepts to select the road that should receive traffic signal priority.

The system detects emergency vehicles, calculates traffic density, and selects the road based on priority rules. A graphical interface displays the four-way intersection and traffic signals.

## Objectives

- Detect emergency vehicles on four roads.
- Calculate traffic density using 2-bit binary inputs.
- Give emergency vehicles the highest priority.
- Select the road with the highest traffic density during normal conditions.
- Handle multiple emergency roads using round-robin selection.
- Handle equal traffic density using tie-breaking logic.
- Display traffic signals through a graphical interface.

## Digital Electronics Concepts

- OR Gate
- Binary Number System
- 2-bit Binary Representation
- Priority Selection
- Comparator Logic
- Sequential Control Concepts

## Working Principle

1. Emergency inputs are checked for all four roads.
2. Traffic density is calculated using 2-bit binary inputs.
3. If an emergency is detected, the emergency road receives priority.
4. If multiple emergency roads are detected, they are selected alternately.
5. If there is no emergency, the road with the highest traffic density is selected.
6. The graphical interface displays the selected road.
7. Traffic signals follow Green, Yellow, and Red phases.

## Signal Timing

| Signal | Duration |
|---|---:|
| Green | 5 seconds |
| Yellow | 2 seconds |
| Red transition | 1 second |

## Technologies Used

- Python
- Tkinter
- Digital Electronics
- VS Code

## Project Structure

```text
Priority-Aware-Smart-Traffic/
│
├── src/
│   ├── emergency_detector.py
│   ├── traffic_density.py
│   ├── priority_selector.py
│   ├── traffic_signal.py
│   └── traffic_gui.py
│
├── tie_counter.txt
├── emergency_counter.txt
├── README.md
└── .gitignore
```

## How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python src/traffic_gui.py
```

5. Click START TRAFFIC SYSTEM.
6. Click STOP SYSTEM to stop the simulation.

## Applications

- Understanding intelligent traffic signal control.
- Demonstrating emergency vehicle priority.
- Learning Digital Electronics through simulation.
- Exploring automated traffic management concepts.

## Future Improvements

- Real-time vehicle detection using cameras.
- Hardware implementation using a microcontroller or FPGA.
- Live traffic density measurement.
- Integration with emergency vehicle communication systems.

## Project Scope

This is a software-based traffic simulation developed for educational purposes. It does not directly control real-world traffic signals.

## Author

Gokila M.
B.E. Electronics and Communication Engineering
