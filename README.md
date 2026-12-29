# Public Transport Simulation

A beginner-friendly Python Computer Graphics project demonstrating **Bus Arrival Scheduling and Passenger Flow** using only **Python**, **Pygame**, and **Tkinter**.

## Features
- Clean 2D road and scenic background (sky gradient, sun, drifting clouds, hills, simple buildings, trees, street lamps, and sidewalk).
- One animated moving bus with rotating wheels, headlights, brake lights, sliding door, window silhouettes, and onboard count display (`ONBOARD: X/12`).
- Three labeled bus stops: **Stop 1: Central**, **Stop 2: Market**, and **Stop 3: Campus**, each with a shelter, bench, stop bay, waiting count, and live ETA board.
- Passengers wait in queues with color-coded destination badges (`1`, `2`, or `3`), exit at their destination stop, and board the bus one by one.
- Live bus arrival schedule showing **Waiting count**, **Next Arrival (ETA)**, **Scheduled arrival time**, and **Last Arrived time**.
- Simple Tkinter controls: **Start / Resume**, **Pause**, and **Reset**.

## Files
- `config.py` — Colors, window size, bus speed, stop positions, capacity, and passenger flow settings.
- `simulation.py` — All Pygame 2D drawing, bus motion, ETA scheduling, and passenger boarding/exiting logic.
- `main.py` — Tkinter GUI window hosting the live Pygame animation, controls, counters, and arrival schedule table.

## How to Run
```bash
python main.py
```

*(Requires Python 3 with `tkinter` and `pygame` installed: `pip install pygame`.)*
