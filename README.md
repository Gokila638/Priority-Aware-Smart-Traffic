# Priority-Aware Smart Traffic Management System

## 1. Project Overview

The **Priority-Aware Smart Traffic Management System** is a traffic management simulation developed using Python and Digital Electronics concepts.

The system selects a road for traffic signal priority based on traffic density and emergency vehicle conditions.

It combines digital circuit simulation using **Logisim Evolution** with Python-based traffic management logic. A graphical user interface displays the traffic conditions and signal operations at a four-way intersection.

## 2. Project Objectives

- Detect emergency vehicle requests on four roads.
- Represent traffic density using 2-bit binary inputs.
- Give emergency vehicles the highest priority.
- Select the road with the highest traffic density during normal conditions.
- Handle multiple emergency requests using round-robin selection.
- Handle equal traffic densities using tie-breaking logic.
- Display traffic signals through a graphical interface.
- Integrate Python with a Logisim Evolution truth table.

## 3. Technologies Used

- Python 3
- Tkinter (Graphical User Interface)
- Logisim Evolution
- Digital Electronics
- Visual Studio Code

## 4. Digital Electronics Concepts

- OR Gate
- Binary Number System
- 2-bit Binary Representation
- Comparator
- Multiplexer (MUX)
- Encoder
- Priority Selection Logic
- Truth Tables
- Signal Control Logic

## 5. System Architecture

The project consists of three main parts:

### A. Logisim Evolution

The digital circuits implement:

- Emergency detection logic
- Traffic density selection
- Priority selection
- Emergency override
- Traffic signal control

The circuit's truth table is exported from Logisim Evolution.

### B. Python Implementation

Python handles:

- Emergency input processing
- Traffic density input handling
- Priority selection
- Round-robin emergency selection
- Tie-breaking logic
- Graphical traffic signal simulation

### C. Python–Logisim Integration

The `logisim_bridge.py` module loads the truth table exported from Logisim Evolution.

Python uses the exported truth table to retrieve the corresponding digital circuit output for supported normal traffic conditions.

When emergency requests or equal-density conditions require round-robin selection, Python handles the selection logic directly.

This integration is file-based. It does not involve live communication with an open Logisim simulator.

## 6. Working Principle

1. Emergency inputs are checked for all four roads.
2. Traffic density is represented using 2-bit binary values.
3. If an emergency is detected, emergency priority is applied.
4. If multiple emergency roads are active, Python selects them using round-robin logic.
5. If there is no emergency, the road with the highest traffic density is selected.
6. When multiple roads have equal maximum density, Python uses tie-breaking logic.
7. For normal conditions with a unique maximum density, Python retrieves the selection from the Logisim truth table.
8. The graphical interface displays the selected road and its traffic signal.

## 7. Traffic Signal Timing

| Signal Phase | Duration |
|---|---:|
| Green | 5 seconds |
| Yellow | 2 seconds |
| Red transition | 1 second |

The signal sequence repeats for the selected roads.

## 8. Project Structure

```text
Priority-Aware-Smart-Traffic/
│
├── src/
│   ├── emergency_detector.py
│   ├── traffic_density.py
│   ├── priority_selector.py
│   ├── traffic_signal.py
│   ├── traffic_gui.py
│   └── logisim_bridge.py
│
├── Smart_Traffic_Management.circ
├── Priority_Selection.txt
├── tie_counter.txt
├── emergency_counter.txt
├── README.md
└── .gitignore
```

## 9. How to Run

### Requirements

- Python 3
- Logisim Evolution for viewing and modifying the digital circuits

### Execution

1. Open the project folder in Visual Studio Code.
2. Open the terminal.
3. Run the following command:

```bash
python src/traffic_gui.py
```

4. The application loads the exported Logisim truth table.
5. Click **START TRAFFIC SYSTEM**.
6. Observe the selected road and traffic signal sequence.
7. Click **STOP SYSTEM** to stop the simulation.

## 10. Testing

The system was tested under different traffic conditions:

- Normal traffic with a unique highest-density road.
- Different traffic density combinations.
- Single