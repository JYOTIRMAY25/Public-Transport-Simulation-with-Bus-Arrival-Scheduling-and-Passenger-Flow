# PROJECT DOCUMENTATION

---

## 1. Title Page

**Project Title:**  
**Public Transport Simulation with Bus Arrival Scheduling and Passenger Flow**

**Subject / Course:** Computer Graphics / Mini Project  
**Degree Program:** Bachelor of Technology (B.Tech) in Computer Science and Engineering  
**Programming Language & Libraries:** Python 3, Pygame, Tkinter  
**Submitted By:** `[Student Name]`  
**Roll Number / USN:** `[Roll Number]`  
**Semester / Section:** `[Semester / Section]`  
**Guided By:** `[Faculty Guide Name]`  
**Department:** Department of Computer Science and Engineering  
**Institution:** `[College / University Name]`  
**Academic Year:** `[2026–2027]`

---

## 2. Abstract

The **Public Transport Simulation with Bus Arrival Scheduling and Passenger Flow** is a beginner-friendly 2D Computer Graphics project developed using **Python**, **Pygame**, and **Tkinter**. The project visually demonstrates how a single city bus operates along a looping route with three bus stops—**Central**, **Market**, and **Campus**—while passengers wait in queues, board the bus, travel to their destination stops, and exit.

The simulation combines two-dimensional scene rendering with real-time scheduling and passenger flow monitoring. A pre-rendered static background (sky gradient, sun, rolling hills, buildings, trees, sidewalk, lamp posts, road, and grass) is layered with animated drifting clouds, walking passengers, a moving bus with rotating wheels and sliding doors, and live ETA signboards at each stop. The Pygame canvas is embedded directly inside a Tkinter desktop dashboard using native binary PPM (`P6`) `PhotoImage` conversion, eliminating the need for any external image library. Alongside the animation, the dashboard provides **Start / Resume**, **Pause**, and **Reset** controls, a live **Visual Route Indicator**, **Passenger Statistics**, a **Bus Occupancy Indicator** (showing occupied/available seats out of 12 and a `FULL` status), a **Bus Arrival Schedule** table, and a color-coded **Live Activity Log**.

---

## 3. Introduction

Computer Graphics plays an important role in making abstract systems easy to understand visually. Public transport operations involve several interacting events happening over time: a vehicle moving along a route, slowing down to enter a stop bay, recording arrival times, estimating arrival times for upcoming stops, and managing passengers who exit and board within a fixed seating capacity.

Rather than describing these concepts only with numbers or text tables, this project turns them into an interactive 2D simulation. Using Python with Pygame for drawing and animation and Tkinter for the user interface, the system allows a student or viewer to watch the complete transport cycle in real time. Every visual component—from the bus body and rotating wheels to the passenger queues and route indicator—is drawn programmatically using basic 2D graphics primitives such as rectangles, rounded rectangles, circles, ellipses, arcs, lines, and polygons.

The project is intentionally kept compact and modular across three Python source files (`config.py`, `simulation.py`, and `main.py`) so that B.Tech Computer Science students can easily read, understand, modify, and explain the complete codebase.

---

## 4. Problem Statement

Understanding bus scheduling, Estimated Time of Arrival (ETA) calculation, and passenger boarding/exiting flow from static diagrams or theory alone can be difficult for beginners. Many existing transport simulators are overly complex, requiring heavy game engines, external databases, multi-lane traffic systems, or intricate city maps that hide the core concepts behind large codebases.

There is a need for a **simple, lightweight, self-contained 2D graphical simulation** that:
- Uses only **Python**, **Pygame**, and **Tkinter** (no external databases or extra graphics libraries).
- Visually simulates one bus moving across three labeled stops in a loop.
- Clearly shows passenger queues, destination stops, exiting and boarding animations, and bus capacity limits.
- Calculates and displays real-time arrival times (ETA, scheduled time, and last arrived time).
- Provides clear controls and live dashboard indicators to start, pause, resume, reset, and observe every event easily.

---

## 5. Objectives

The main objectives of this project are:

1. To design and render an attractive 2D roadside scene containing a sky gradient, sun, drifting clouds, hills, background buildings, trees, lamp posts, sidewalk, marked road, and three bus stop shelters.
2. To animate a single moving city bus (`ROUTE 01`) with smooth slowdown near stops, rotating wheels, headlight beam, brake light feedback, animated sliding doors, and visible onboard passenger silhouettes.
3. To implement a three-stop looping route (**Stop 1: Central**, **Stop 2: Market**, **Stop 3: Campus**) with continuous left-to-right wrap-around movement.
4. To simulate realistic passenger flow where passengers wait in queues with numbered destination badges, exit first at their destination stop, board one by one up to a capacity of 12, and respawn periodically.
5. To compute live bus arrival estimates (ETA in seconds), scheduled arrival times (`MM:SS`), and last arrival timestamps for every stop.
6. To integrate the Pygame animation cleanly inside a Tkinter desktop window with **Start / Resume**, **Pause**, and **Reset** controls.
7. To display live monitoring tools: **Passenger Statistics** (Boarded, Exited, Waiting, Onboard, Sim Time, Free Seats), a **Visual Route Indicator**, a **Bus Occupancy Indicator** (with `AVAILABLE`, `BUSY`, and `FULL` states), and a color-coded **Live Activity Log**.

---

## 6. Hardware and Software Requirements

### 6.1 Hardware Requirements (Minimum)
- **Processor:** Dual-core CPU (Intel Core i3 / AMD Ryzen 3 or equivalent)
- **RAM:** 4 GB minimum (8 GB recommended)
- **Storage:** ~50 MB free disk space (for Python, Pygame, and project files)
- **Display:** Minimum resolution of 1024 × 850 (recommended 1280 × 900 or higher, since the application window requests approximately `990 × 839` pixels)
- **Input Devices:** Standard keyboard and mouse

### 6.2 Software Requirements
- **Operating System:** Windows 10/11 (also compatible with Linux/macOS with Tkinter and Pygame installed)
- **Programming Language:** Python 3.x (tested on **Python 3.11.9**)
- **Libraries Used:**
  - `pygame` (tested on **Pygame 2.6.1** / SDL 2.28.4)
  - `tkinter` (built into standard Python)
  - Python standard library modules: `math`, `random`, `time`
- **Code Editor / IDE:** Any text editor or IDE (VS Code, IDLE, PyCharm, etc.)

### 6.3 Installation and Execution
```bash
pip install pygame
python main.py
```
To run the standalone Pygame preview/test without Tkinter:
```bash
python simulation.py
```

---

## 7. Technologies Used: Python, Pygame and Tkinter

### 7.1 Python
Python serves as the core programming language. Its clear syntax, object-oriented classes (`Passenger`, `BusStop`, `Bus`, `TransportSimulation`, `TransportApp`), and built-in modules (`math`, `random`, `time`) make the simulation concise and beginner-friendly.

### 7.2 Pygame
Pygame is used as the **2D graphics and animation engine**. In this project, it does **not** open a separate SDL window. Instead, all graphics are rendered onto an offscreen `pygame.Surface` of size `960 × 440` pixels using:
- `pygame.draw.line`, `pygame.draw.rect`, `pygame.draw.circle`, `pygame.draw.ellipse`, `pygame.draw.arc`, and `pygame.draw.polygon`
- `pygame.SRCALPHA` surface blending for the semi-transparent headlight beam
- `pygame.font.SysFont` (using `"segoeui"`) for on-canvas labels, stop boards, route tags, and the status HUD
- `pygame.image.tobytes(surface, "RGB")` to export each rendered frame for display inside Tkinter

### 7.3 Tkinter
Tkinter builds the **desktop user interface and dashboard** around the animation, including:
- Title header banner and frame layout (`tk.Frame`, `tk.Label`)
- Image label hosting the live Pygame frame via `tk.PhotoImage`
- Interactive buttons (`tk.Button`) for **Start / Resume**, **Pause**, and **Reset**
- Vector-based mini-visualizations (`tk.Canvas`) for the **Visual Route Indicator**, **Bus Occupancy Bar**, and colored stop dots
- Scrollable, tag-colored text area (`tk.Text` + `tk.Scrollbar`) for the **Live Activity Log**
- Non-blocking animation timer loop using `root.after(frame_delay_ms, self._tick)` targeting **30 FPS**

### 7.4 Bridging Pygame and Tkinter (No Extra Libraries)
Instead of relying on Pillow (`PIL`) or platform-specific window embedding (`SDL_WINDOWID`), `main.py` converts each Pygame `Surface` directly into a binary **PPM (`P6`)** image buffer in memory:

```python
def surface_to_photoimage(surface):
    width, height = surface.get_size()
    rgb_bytes = pygame.image.tobytes(surface, "RGB")
    ppm_header = f"P6\n{width} {height}\n255\n".encode("ascii")
    return tk.PhotoImage(data=ppm_header + rgb_bytes)
```

Because Tkinter natively understands binary PPM data, the Pygame scene embeds smoothly and reliably inside the Tkinter window using only Python, Pygame, and Tkinter.

---

## 8. System Architecture

The project follows a clean **three-module layered architecture** separating configuration, simulation/rendering logic, and the GUI dashboard.

```text
+-------------------------------------------------------------------+
|                        config.py                                  |
|  Constants, dimensions, bus/passenger parameters, stop positions, |
|  Pygame RGB color palette, Tkinter hex UI theme colors            |
+------------------------------+------------------------------------+
                               |
          imported by both     |
        +----------------------+----------------------+
        |                                             |
        v                                             v
+-----------------------------------+   +---------------------------+
|         simulation.py             |   |         main.py           |
|  - Helper drawing functions       |   |  - TransportApp (Tkinter) |
|  - Passenger class                |-->|  - Header & canvas label  |
|  - BusStop class                  |   |  - Route Map Canvas       |
|  - Bus class                      |   |  - Controls (Start/Pause/ |
|  - TransportSimulation controller |   |    Reset)                 |
|  - Renders 960x440 Pygame Surface |   |  - Passenger Stats card   |
|  - Computes ETAs, stats, route    |   |  - Occupancy Bar card     |
|    progress & activity log        |   |  - Arrival Schedule table |
|                                   |   |  - Live Activity Log      |
+-----------------------------------+   +---------------------------+
```

**Data Flow per Frame (~30 FPS):**
1. `TransportApp._tick()` computes elapsed frame time `dt` (clamped between `0.001s` and `0.08s`).
2. `self.sim.update(dt)` updates drifting clouds, simulation clock, walking passengers, passenger spawning, bus motion/stop phases, and stop ETAs.
3. `self.sim.render()` composites the static background, clouds, stop bays, shelters, waiting/walking passengers, bus, and HUD onto `self.surface`.
4. `surface_to_photoimage()` converts the RGB buffer to a Tkinter `PhotoImage` and updates `self.canvas_label`.
5. `self._update_dashboard()` refreshes button states, passenger statistics, occupancy bar, route map indicator, activity log, and schedule table.

---

## 9. Module Descriptions

### 9.1 `config.py` (168 lines)
Central configuration module holding all tunable parameters:
- **Canvas & Layout:** `CANVAS_WIDTH = 960`, `CANVAS_HEIGHT = 440`, `TARGET_FPS = 30`, and vertical band coordinates (`SKY_BOTTOM_Y = 256`, `SIDEWALK_TOP_Y = 256`, `SIDEWALK_BOTTOM_Y = 302`, `ROAD_TOP_Y = 302`, `ROAD_CENTER_Y = 350`, `ROAD_BOTTOM_Y = 398`, `GRASS_BOTTOM_Y = 440`).
- **Bus Settings:** `BUS_WIDTH = 136`, `BUS_HEIGHT = 56`, `BUS_Y = 290`, `BUS_START_X = 8.0`, `BUS_DOOR_OFFSET_X = 104`, `BUS_SPEED = 115.0`, `BUS_CAPACITY = 12`, `BUS_LOOP_MARGIN = 90`.
- **Passenger Flow Settings:** `INITIAL_WAITING_COUNTS = [3, 2, 2]`, `MAX_WAITING_PER_STOP = 6`, `ACTION_INTERVAL = 0.45`, `DEPART_PAUSE = 0.55`, `EST_DWELL_SECONDS = 3.2`, `SPAWN_INTERVAL_MIN = 4.0`, `SPAWN_INTERVAL_MAX = 7.0`, `WALK_SPEED = 58.0`, `ACTIVITY_LOG_MAX_ITEMS = 30`.
- **Stop Definitions:** Three stops evenly spaced by 295 px:
  - Stop 1: **Central** (`x = 190`, RGB `(46, 134, 193)`)
  - Stop 2: **Market** (`x = 485`, RGB `(39, 174, 96)`)
  - Stop 3: **Campus** (`x = 780`, RGB `(211, 84, 0)`)
- **Color Palettes:** `COLORS` (RGB tuples for Pygame), `PASSENGER_COLORS` (8 shirt colors), `SKIN_TONES` (4 tones), and `UI_COLORS` (hex colors for Tkinter widgets).

### 9.2 `simulation.py` (1,037 lines)
Contains all 2D rendering helpers and simulation state logic:
- **Helper Functions:**
  - `format_clock(seconds)` — formats seconds as `MM:SS`.
  - `draw_rounded_rect(...)` — draws rounded rectangles cleanly.
  - `draw_sky_gradient(...)` — draws a 3-stop vertical sky gradient line by line.
  - `draw_cloud(...)`, `draw_tree(...)`, `draw_lamp_post(...)` — procedural scenery helpers.
- **`Passenger` Class:** Tracks `origin_stop`, `destination_stop`, `(x, y)`, `(target_x, target_y)`, `shirt_color`, `skin_color`, `state` (`"waiting"`, `"boarding"`, `"onboard"`, `"exiting"`, `"done"`), and `walk_phase`. Implements `update_walk(dt)` for smooth movement and `draw(...)` with leg swing, body bob, hair arc, shadow, and optional destination badge.
- **`BusStop` Class:** Stores stop metadata, calculates aligned stopping position `stop_bus_x = self.x + 18 - config.BUS_DOOR_OFFSET_X`, manages `waiting_passengers`, `last_arrival_time`, and `eta_seconds`, and provides `queue_slot_position(...)`, `draw_road_bay(...)`, and `draw_shelter(...)` (shelter glass, bench, roof badge, signpost `B`, and live `ETA`/`Wait` board).
- **`Bus` Class:** Stores position `x`, `y`, `speed`, `wheel_angle`, `door_open` (`0.0` to `1.0`), `state` (`"ready"`, `"moving"`, `"stopped"`), `next_stop_index`, `current_stop_index`, and `passengers` list (max 12). `draw(...)` renders shadow, body, lower shading, navy stripe (`ONBOARD: X/12`), `ROUTE 01` roof sign, 3 windows showing up to 4 seated passenger silhouettes each, sliding doors, windshield, translucent headlight beam, brake light, and 2 rotating wheels.
- **`TransportSimulation` Class:** Orchestrates static background pre-rendering (`_build_static_background`), drifting clouds, passenger spawning (`_update_spawning`), walking animations (`_update_passengers`), bus state machine (`_update_bus`), loop-aware ETA calculation (`update_etas`, `_distance_along_loop`, `_estimate_current_dwell_remaining`), activity logging (`log_event`), HUD drawing (`_draw_hud`), frame composition (`render`), and read-only helpers for Tkinter (`get_passenger_stats`, `get_route_progress`). Also contains an `if __name__ == "__main__":` standalone preview/test block that saves `step3_waiting.png`, `step3_boarding.png`, and `step3_exiting.png`.

### 9.3 `main.py` (732 lines)
Implements the Tkinter GUI (`TransportApp`) and frame bridge:
- `surface_to_photoimage(surface)` — converts Pygame RGB surface bytes into a `tk.PhotoImage`.
- `_build_header()` — navy blue title banner (`#1F3A5F`).
- `_build_canvas_area()` — bordered container holding the live `960 × 440` Pygame canvas image.
- `_build_route_indicator()` & `_update_route_indicator()` — horizontal `ROUTE MAP` Tkinter `Canvas` (`932 × 34`) connecting Central, Market, and Campus with a dotted loop-back hint, active stop halo, moving `BUS` marker badge, and live text location status.
- `_build_dashboard()` — 3-column bottom dashboard containing:
  - **Left column:** `CONTROLS` (`Start`/`Resume`, `Pause`, `Reset`), `PASSENGER STATISTICS` (`BOARDED`, `EXITED`, `WAITING`, `ONBOARD`, `SIM TIME`, `FREE SEATS`), and `BUS OCCUPANCY` (12-segment progress bar + `AVAILABLE` / `BUSY` / `FULL` badge).
  - **Middle column:** `BUS ARRIVAL SCHEDULE` table (`Bus Stop`, `Wait`, `ETA`, `Sched`, `Last`) with colored stop dots and legend note.
  - **Right column:** `LIVE ACTIVITY LOG` scrollable `tk.Text` widget with color-coded tags (`time`, `arrival`, `board`, `exit`, `full`, `info`).
- `_sync_button_states()`, `on_start()`, `on_pause()`, `on_reset()`, `on_close()` — lifecycle and button handlers.
- `_tick()` — non-blocking `root.after()` update loop capped at `dt <= 0.08s`.

---

## 10. Algorithms and Working Methodology

### 10.1 Simulation Loop with Delta Time (`dt`)
Instead of assuming every frame takes the exact same time, the simulation measures real elapsed time using `time.perf_counter()`:
1. Compute `dt = min(0.08, max(0.001, now - last_frame_time))`.
2. Advance clouds whenever `not self.paused` (so the sky feels alive even before pressing Start).
3. If `self.running` and `not self.paused`, increment `self.sim_time += dt`, decrement `event_banner_timer`, and call `_update_passengers(dt)`, `_update_spawning(dt)`, `_update_bus(dt)`, and `update_etas()`.
4. Re-render the scene onto `self.surface`, display it via `PhotoImage`, refresh dashboard widgets, and schedule the next frame with `root.after(33, self._tick)`.

Capping `dt` at `0.08` seconds prevents the bus from jumping past a stop if the user drags the window or the system pauses briefly.

### 10.2 Bus Movement and Stop State Machine
The bus operates using two top-level states (`"moving"` and `"stopped"`, plus `"ready"` before Start) and four stop sub-phases (`"idle"`, `"exiting"`, `"boarding"`, `"departing"`):
1. **Moving:**
   - Close sliding door smoothly (`door_open` decreases toward `0.0`).
   - Compute `dist = target_stop.stop_bus_x - bus.x`.
   - Apply smooth deceleration when `0 < dist < 55`:  
     `speed = max(42.0, BUS_SPEED * (dist / 55.0))`
   - When `0 <= dist <= move_step + 1.5`: snap bus to `stop_bus_x`, record `last_arrival_time = sim_time`, log an `"arrival"` event, show the blue top banner, and enter `"stopped"` / `"exiting"`.
   - Otherwise, advance `bus.x += move_step` and spin wheels by `wheel_angle += move_step * 0.085`. If `bus.x > loop_right`, wrap cleanly to `loop_left`.
2. **Stopped (`"exiting"` phase):**
   - Open sliding door smoothly (`door_open` increases toward `1.0`).
   - Every `0.45s`, find one onboard passenger whose `destination_stop == stop.index`. Pop from `bus.passengers`, place at the bus door, assign a walking target on the sidewalk, add to `active_passengers`, increment `total_exited`, and log an `"exit"` event.
   - When no more onboard riders need this stop, switch to `"boarding"`.
3. **Stopped (`"boarding"` phase):**
   - Every `0.45s`, check whether `waiting_passengers` is non-empty and `len(bus.passengers) + pending_boarding < BUS_CAPACITY (12)`.
   - If allowed, pop the front passenger, set state to `"boarding"` walking toward `(bus.door_x, SIDEWALK_BOTTOM_Y - 12)`, and shift the remaining queue forward (`_realign_stop_queue`).
   - If waiting riders remain when the bus is already full (`12/12`), log one `"full"` event for that stop visit.
   - Once no more riders can board and no rider is mid-walk to the door, switch to `"departing"`.
4. **Stopped (`"departing"` phase):**
   - Wait `DEPART_PAUSE = 0.55s`, display a summary banner (`"Stop: X exited, Y boarded"`), advance `next_stop_index = (finished_idx + 1) % 3`, and return to `"moving"`.

### 10.3 Passenger Walking and Spawning Algorithm
- **Walking (`update_walk(dt)`):** Computes Euclidean distance `dist = hypot(target_x - x, target_y - y)`. Moves linearly at `WALK_SPEED = 58.0` px/s along the unit vector `(dx/dist, dy/dist)` while incrementing `walk_phase += dt * 11.0`. Once a `"boarding"` passenger arrives at the door, they move into `bus.passengers`, `total_boarded` increments, and a `"board"` log entry is recorded.
- **Spawning (`_update_spawning(dt)`):** Uses a countdown timer randomized between `4.0s` and `7.0s`. When it reaches `0`, selects a random stop with fewer than `MAX_WAITING_PER_STOP (6)` waiting passengers where the bus is not currently stopped, picks a random destination different from the origin, and appends a new `Passenger` at the end of the queue.

### 10.4 Loop-Aware ETA Calculation Algorithm
For each stop `s`:
1. If the bus is currently stopped at `s`, set `eta_seconds = 0.0`.
2. Otherwise:
   - If stopped at another stop, initialize `eta` to `_estimate_current_dwell_remaining()`, which calculates `max(0.4, (to_exit + to_board) * ACTION_INTERVAL + DEPART_PAUSE)`, and begin traversal from the **next** stop `(current_stop_index + 1) % 3` so the current dwell time is never double-counted.
   - If moving, initialize `eta = 0.0` and begin traversal from `next_stop_index`.
3. Walk forward around the 3-stop loop:
   - Add travel time `_distance_along_loop(cursor_x, candidate.stop_bus_x) / BUS_SPEED`, where negative distances wrap around by adding `loop_length = (960 + 90) - (-90) = 1140` px.
   - Stop once `candidate.index == s.index`.
   - Otherwise, add `EST_DWELL_SECONDS (3.2s)` for the intermediate stop and advance `cursor_x` and `idx`.

### 10.5 Route Progress Calculation (`get_route_progress`)
Maps the bus position between Central (`x0 = stop_bus_x` of Stop 1) and Campus (`x2 = stop_bus_x` of Stop 3) onto `[0.0, 1.0]`:
- At Stop 1 (`Central`): `0.0`
- At Stop 2 (`Market`): `0.5`
- At Stop 3 (`Campus`): `1.0`
- When `bus.x > x2`: `wrapping = True` (`progress = 1.0`)
- When `bus.x < x0`: `wrapping = False` (`progress = 0.0`)

---

## 11. Flowchart

```mermaid
flowchart TD
    A(["Start: python main.py"]) --> B["Initialize Pygame Surface,<br/>Config, 3 Bus Stops, Bus &amp; Tkinter UI"]
    B --> C["Reset State:<br/>Initial Waiting [3, 2, 2], Bus Ready"]
    C --> D["Enter Tkinter _tick() Loop (~30 FPS)"]
    D --> E{"Is Simulation<br/>Running &amp; Not Paused?"}
    E -- No --> F["Keep Clouds Drifting (if not paused)<br/>Render Frame &amp; Sync UI"]
    F --> D
    E -- Yes --> G["Update sim_time, Walking Passengers<br/>&amp; Random Spawning"]
    G --> H{"Bus State?"}
    H -- Moving --> I["Close Door, Slow Down Near Stop,<br/>Move Bus &amp; Rotate Wheels"]
    I --> J{"Reached Target<br/>Stop Bay?"}
    J -- No --> K["Wrap Left-to-Right if Past Edge"]
    K --> L["Update ETAs for All 3 Stops"]
    J -- Yes --> M["Snap to Bay, Record Last Arrival,<br/>Log Arrival Event, Enter Exiting Phase"]
    M --> L
    H -- Stopped --> N["Open Sliding Door"]
    N --> O{"Stop Phase?"}
    O -- Exiting --> P["Pop Riders Whose Destination = Stop<br/>Every 0.45s &amp; Walk Out, Log Exit"]
    P --> L
    O -- Boarding --> Q["Board Waiting Riders Every 0.45s<br/>If Onboard + Pending &lt; 12; Else Log FULL"]
    Q --> L
    O -- Departing --> R["Wait 0.55s, Show Summary Banner,<br/>Set Next Stop &amp; Switch to Moving"]
    R --> L
    L --> S["Render Pygame Surface &amp;<br/>Convert RGB Bytes to PPM PhotoImage"]
    S --> T["Update Dashboard:<br/>Stats, Occupancy, Route Map, Log"]
    T --> D
```

---

## 12. Computer Graphics Concepts Used

This project demonstrates several core 2D Computer Graphics concepts in a practical, easy-to-follow way:

1. **2D Coordinate System:**
   Uses Pygame's top-left origin coordinate system (`(0, 0)` at top-left, `x` increasing right to `960`, `y` increasing down to `440`). The scene is cleanly organized into horizontal bands: sky (`y: 0–256`), sidewalk (`256–302`), road (`302–398`), and grass (`398–440`).

2. **Color Gradient (Linear Interpolation):**
   `draw_sky_gradient()` computes smooth sky transitions between three RGB stops (`sky_top`, `sky_mid`, `sky_bottom`) using linear interpolation:  
   `color[i] = start[i] + (end[i] - start[i]) * t` for each channel `R, G, B`.

3. **2D Drawing Primitives:**
   Every object is built procedurally from geometric primitives—no external image sprites are required:
   - `line`: sky gradient bands, sidewalk joints, glass reflections, grass tufts, passenger legs, rotating wheel spokes.
   - `rect` / rounded `rect`: buildings, windows, road, stop bays, shelter bench, bus body, sliding door panels, HUD pills.
   - `circle`: sun glow/core, cloud puffs, tree canopies, bus wheels/rims, headlights, passenger heads, stop sign badges.
   - `ellipse`: rolling hills, ground shadows under shelters, bus, and passengers.
   - `arc`: hair caps on passenger heads.
   - `polygon`: translucent headlight beam.

4. **Offscreen Buffering & Static Background Caching (Pre-rendering):**
   To keep rendering fast and flicker-free, the static elements (sky gradient, sun, hills, buildings, trees, sidewalk, lamp posts, road, and grass) are drawn **once** onto `self.background`. Every frame starts by copying (`blit`) that cached surface before drawing only the dynamic layers.

5. **Painter's Algorithm (Layer Ordering):**
   Objects are drawn strictly from back to front so closer elements naturally cover farther ones:
   1. Cached static background
   2. Drifting clouds
   3. Painted road stop bays
   4. Bus stop shelters and ETA signboards
   5. Waiting passengers (standing on the sidewalk)
   6. Active walking passengers (boarding / exiting)
   7. Moving bus (foreground upper road lane)
   8. Top status HUD and arrival notification banner

6. **Alpha Blending (Transparency):**
   The headlight beam uses a small `48 × 24` surface created with `pygame.SRCALPHA` and filled with `(255, 248, 170, 55)`, producing a soft translucent light cone over the dark asphalt.

7. **Procedural Animation & Rotation:**
   - **Translation:** Bus position (`bus.x`), cloud positions (`cloud["x"]`), and passenger walking positions (`pax.x`, `pax.y`) move smoothly using velocity × `dt`.
   - **Rotation:** Wheel spokes rotate using trigonometry (`cos(wheel_angle)`, `sin(wheel_angle)`), with `wheel_angle` proportional to distance traveled.
   - **Articulated Door Slide:** Two opposing door panels slide outward by `int(door_open * (half - 1))` pixels when stopped and close smoothly when departing.
   - **Cyclic Walking Motion:** Walking legs swing and bodies bob using `sin(walk_phase)`.

8. **Frameless Image Blitting & Scaling:**
   Using `draw_cloud(..., scale)` and `draw_tree(..., scale)`, reusable drawing routines generate varied cloud and tree sizes across the scene. Finally, the completed Pygame frame is serialized to raw RGB bytes and transferred to Tkinter via binary PPM (`P6`).

---

## 13. Screenshots Section (Placeholders)

Insert captured screenshots of the running application into each placeholder below before final submission.

1. **Figure 1: Initial Ready State**  
   *Description:* Full application window before pressing Start, showing the 2D scene, 3 bus stops with initial waiting queues (`3`, `2`, `2`), `ONBOARD: 0/12`, `ROUTE MAP` before Central, `AVAILABLE` occupancy bar, and empty log (`Simulation ready — press Start.`).  
   > `[ INSERT SCREENSHOT 1: Initial Ready State ]`

2. **Figure 2: Bus Moving Between Stops**  
   *Description:* Bus driving along the road with headlight beam and rotating wheels, `ROUTE MAP` highlighting progress between stops, and updated ETA values.  
   > `[ INSERT SCREENSHOT 2: Bus Moving Between Stops ]`

3. **Figure 3: Bus Stopped for Boarding & Exiting**  
   *Description:* Bus stopped inside a stop bay with sliding door open, brake light turned bright red, `HERE` displayed on the stop board, passengers walking to board or exit, and seated silhouettes visible in the windows.  
   > `[ INSERT SCREENSHOT 3: Boarding and Exiting at a Stop ]`

4. **Figure 4: Occupancy Indicator (BUSY / FULL Status)**  
   *Description:* Dashboard showing high occupancy / `FULL (12/12)` red status badge, filled 12-segment seat bar, and `Bus FULL` entry in the Live Activity Log.  
   > `[ INSERT SCREENSHOT 4: Bus FULL Status & Activity Log ]`

5. **Figure 5: Complete Dashboard with Live Activity Log**  
   *Description:* Full window after completing a loop past Central, Market, and Campus, showing populated `Last` arrival times, live passenger statistics, and color-coded activity log entries.  
   > `[ INSERT SCREENSHOT 5: Full Dashboard After Loop ]`

6. **Figure 6: Paused State**  
   *Description:* Simulation paused mid-trip showing the `Resume` button active, frozen clock, `Paused` route label, and preserved activity log.  
   > `[ INSERT SCREENSHOT 6: Paused Simulation State ]`

---

## 14. Testing and Results

Each component was tested incrementally using automated Python checks and visual snapshot inspection.

| Test Case | Test Description | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Standalone scene render (`python simulation.py`) | Generates scene, bus stops, waiting riders, boarding/exiting transitions, and prints accurate ETA summary | Completed cleanly (`t=7.0s`, `Onboard=2/12`, `Boarded=3`, `Exited=1`, `Central ETA=13.3s`, `Market=0.0s`, `Campus=5.4s`) | **PASS** |
| **TC-02** | Initial state on app launch | `Sim Time = 00:00`, `Boarded = 0`, `Exited = 0`, `Waiting = 7`, `Onboard = 0/12`, `Free Seats = 12`, `AVAILABLE` badge, empty log | All initial values matched exactly | **PASS** |
| **TC-03** | Passenger statistics consistency | After 18s running: `boarded - exited == onboard` and `onboard + available == 12` | Verified (`boarded=8`, `exited=4`, `onboard=4`, `available=8`, `waiting=2`) | **PASS** |
| **TC-04** | Visual route indicator & loop wrap | Visits all 3 stops (`{0, 1, 2}`), tracks motion between stops, sets `wrapping=True` after Campus | Verified `visited={0, 1, 2}`, `moving_between=True`, `wrapping=True` | **PASS** |
| **TC-05** | Bus occupancy states | `0/12 → AVAILABLE` (green), `9/12 → BUSY` (amber), `12/12 → FULL` (red) | All three badges, colors, and seat counts verified | **PASS** |
| **TC-06** | Live activity log & `FULL` notice | Logs `arrival`, `board`, `exit`, and `full` events with timestamps | Logged 21 events across 25s including `arrival`, `board`, `exit`; forced `12/12` test logged `full` | **PASS** |
| **TC-07** | Pause and Resume controls | Time and log freeze during Pause, button reads `Resume`, simulation continues on Resume | Verified exact preservation of time and log during Pause, normal advancement on Resume | **PASS** |
| **TC-08** | Reset control | Clears time, counters, bus passengers, stop arrival history, and activity log; restores 7 waiting riders | All values reset cleanly to initial state and button label returned to `Start` | **PASS** |
| **TC-09** | Compact window size & live launch | Fits cleanly with `960px` canvas and runs via `python main.py` without exceptions | Window requested size `990 × 839`; live launch ran cleanly with zero errors | **PASS** |

> **Code Inspection Note (Minor Known Issue):** While inspecting `main.py` for this documentation, lines **674–699** (the loop updating the Tkinter `BUS ARRIVAL SCHEDULE` table rows for `Wait`, `ETA`, `Sched`, and `Last`) are currently placed inside `_update_activity_log()` below the early-return check `if self.sim.log_version == self.last_log_version: return`. As a result, the on-canvas Pygame ETA signboards update every frame, while the Tkinter schedule table rows only refresh when a new activity log event is added. (Source code was left unmodified as requested.)

---

## 15. Advantages and Limitations

### 15.1 Advantages
- **Zero Extra Dependencies:** Runs purely with Python, Pygame, and Tkinter—no database, Pillow, NumPy, or web server required.
- **Cross-Platform Frame Embedding:** Using native PPM (`P6`) conversion avoids platform-specific `SDL_WINDOWID` bugs and focus issues.
- **Clear & Modular Code:** Separating constants (`config.py`), simulation/graphics (`simulation.py`), and UI (`main.py`) makes it easy for students to read and tweak.
- **Smooth & Responsive Rendering:** Pre-rendering the static background once keeps CPU usage low even at 30 FPS.
- **Rich Visual Feedback:** Combines animated roadside graphics with a route bar, occupancy gauge, arrival schedule, and color-coded live log.
- **Accurate Conservation:** Every passenger is tracked consistently (`boarded - exited = onboard`, `onboard + available = 12`).

### 15.2 Limitations
- **Single Bus and Single Lane:** Only one bus (`ROUTE 01`) travels left-to-right; no overtaking, opposing lanes, or other traffic exist.
- **Fixed Linear Loop:** Models three fixed stops (**Central**, **Market**, **Campus**) rather than an interactive city map or branching routes.
- **No Persistent Storage:** All statistics and activity logs reside in memory and are cleared when reset or closed.
- **Fixed Window Size:** Window resizing is disabled (`resizable(False, False)`) to match the fixed `960 × 440` Pygame canvas.
- **No User-Configurable Controls in UI:** Speed, capacity, and spawn intervals are changed by editing `config.py` rather than sliders inside the GUI.
- **Tkinter Schedule Table Refresh Coupling:** As noted in Section 14, the schedule table update loop in `main.py` lines 674–699 currently sits inside `_update_activity_log()`, so those table cells refresh only when `log_version` changes instead of every frame.

---

## 16. Future Scope

The simulation can be extended in future versions with the following enhancements:
1. Move the schedule table refresh loop in `main.py` back into `_update_dashboard()` so table ETAs update smoothly every frame.
2. Add **multiple buses** running staggered schedules along the same route (with spacing or bunching visualization).
3. Support **user controls** in Tkinter to adjust simulation speed (`0.5×`, `1×`, `2×`) and passenger spawn rate live.
4. Add **day/night lighting transitions** with glowing street lamps and bus headlights.
5. Support **CSV/text export** of the activity log and trip statistics for analysis.
6. Allow adding **more stops** or toggling between one-way and two-way traffic routes.

---

## 17. Conclusion

The **Public Transport Simulation with Bus Arrival Scheduling and Passenger Flow** successfully fulfills its goal as a clean, beginner-friendly B.Tech Computer Science Computer Graphics project. By combining **Python**, **Pygame**, and **Tkinter**, it demonstrates essential 2D graphics techniques—coordinate systems, linear color gradients, geometric primitives, static background caching, painter's algorithm layering, alpha blending, procedural translation/rotation animation, and offscreen PPM frame embedding—alongside practical software concepts such as state machines, delta-time animation loops, loop-aware ETA scheduling, and passenger queue management.

The modular three-file structure (`config.py`, `simulation.py`, and `main.py`) keeps every feature easy to trace, modify, and present, making it a strong foundation for learning interactive computer graphics and simulation design.
