"""Configuration constants for the Public Transport Simulation.

Edit values in this file to customize colors, speeds, stop names,
bus capacity, or window size.
"""

# ---------------------------------------------------------------------------
# Window and Canvas Dimensions
# ---------------------------------------------------------------------------
CANVAS_WIDTH = 960
CANVAS_HEIGHT = 440
TARGET_FPS = 30

# Road and scenery vertical layout (y coordinates in pixels)
SKY_BOTTOM_Y = 256
SIDEWALK_TOP_Y = 256
SIDEWALK_BOTTOM_Y = 302
ROAD_TOP_Y = 302
ROAD_CENTER_Y = 350
ROAD_BOTTOM_Y = 398
GRASS_BOTTOM_Y = CANVAS_HEIGHT

# ---------------------------------------------------------------------------
# Bus Settings
# ---------------------------------------------------------------------------
BUS_WIDTH = 136
BUS_HEIGHT = 56
BUS_Y = 290                 # Top edge of bus body (wheels rest in upper road lane)
BUS_START_X = 8.0           # Starting x position (approaching Stop 1)
BUS_DOOR_OFFSET_X = 104     # Door center offset from bus.x
BUS_SPEED = 115.0           # Normal cruising speed (pixels per second)
BUS_CAPACITY = 12           # Maximum passengers allowed on the bus
BUS_LOOP_MARGIN = 90        # Offscreen buffer on left and right for looping

# ---------------------------------------------------------------------------
# Passenger Flow Settings
# ---------------------------------------------------------------------------
INITIAL_WAITING_COUNTS = [3, 2, 2]   # Starting waiting passengers at Stops 1, 2, 3
MAX_WAITING_PER_STOP = 6             # Max queue size per stop
ACTION_INTERVAL = 0.45               # Seconds between each passenger exiting/boarding
DEPART_PAUSE = 0.55                  # Short pause after boarding before driving off
EST_DWELL_SECONDS = 3.2              # Estimated stop dwell time used for ETA calculation
SPAWN_INTERVAL_MIN = 4.0             # Minimum seconds between new passenger arrivals
SPAWN_INTERVAL_MAX = 7.0             # Maximum seconds between new passenger arrivals
WALK_SPEED = 58.0                    # Passenger walking speed (pixels per second)
ACTIVITY_LOG_MAX_ITEMS = 30          # Maximum entries kept in the live activity log

# ---------------------------------------------------------------------------
# Bus Stops (3 evenly spaced stops)
# ---------------------------------------------------------------------------
STOP_DEFINITIONS = [
    {"name": "Central", "x": 190, "color": (46, 134, 193)},
    {"name": "Market",  "x": 485, "color": (39, 174, 96)},
    {"name": "Campus",  "x": 780, "color": (211, 84, 0)},
]

# ---------------------------------------------------------------------------
# Color Palette (Simple, clean, attractive flat 2D colors)
# ---------------------------------------------------------------------------
COLORS = {
    # Sky & background
    "sky_top": (118, 185, 240),
    "sky_mid": (171, 217, 250),
    "sky_bottom": (228, 243, 255),
    "sun_core": (255, 224, 102),
    "sun_glow": (255, 240, 179),
    "cloud": (255, 255, 255),
    "cloud_shadow": (225, 238, 250),
    "hill_far": (146, 199, 162),
    "hill_near": (115, 179, 132),

    # Simple background buildings & trees
    "building_palette": [
        (182, 200, 218),
        (196, 208, 220),
        (169, 190, 212),
        (208, 214, 222),
    ],
    "building_window": (235, 246, 255),
    "tree_trunk": (121, 85, 61),
    "tree_dark": (63, 135, 79),
    "tree_light": (92, 168, 99),

    # Sidewalk, road & grass
    "sidewalk": (216, 220, 224),
    "sidewalk_line": (193, 198, 204),
    "curb": (162, 168, 176),
    "road": (66, 73, 84),
    "road_stripe": (245, 247, 250),
    "road_dash": (245, 198, 70),
    "stop_bay": (82, 91, 105),
    "grass": (106, 176, 98),
    "grass_tuft": (84, 152, 78),
    "lamp_pole": (82, 92, 104),
    "lamp_glow": (255, 239, 170),

    # Bus shelter
    "shelter_metal": (72, 84, 96),
    "shelter_glass": (210, 233, 248),
    "shelter_bench": (145, 100, 62),
    "sign_bg": (250, 252, 255),

    # Bus
    "bus_body": (242, 184, 46),
    "bus_body_dark": (214, 154, 24),
    "bus_stripe": (34, 87, 154),
    "bus_window": (198, 232, 250),
    "bus_window_frame": (52, 62, 74),
    "bus_tire": (38, 42, 48),
    "bus_rim": (192, 200, 210),
    "headlight": (255, 248, 190),
    "taillight_off": (145, 48, 48),
    "taillight_on": (255, 72, 64),
    "door_panel": (192, 214, 228),

    # HUD / Text
    "text_dark": (34, 43, 56),
    "text_light": (250, 252, 255),
    "hud_bg": (34, 43, 56),
    "hud_accent": (46, 134, 193),
    "status_moving": (46, 160, 96),
    "status_boarding": (230, 126, 34),
    "status_paused": (140, 150, 165),
}

# Cheerful passenger shirt colors
PASSENGER_COLORS = [
    (231, 76, 60),    # Coral red
    (52, 152, 219),   # Sky blue
    (155, 89, 182),   # Soft purple
    (26, 188, 156),   # Teal
    (243, 156, 18),   # Amber
    (232, 67, 147),   # Pink
    (46, 204, 113),   # Mint green
    (52, 73, 94),     # Navy
]

SKIN_TONES = [
    (245, 205, 175),
    (226, 176, 136),
    (198, 142, 98),
    (155, 102, 68),
]

# ---------------------------------------------------------------------------
# Tkinter UI Theme Colors
# ---------------------------------------------------------------------------
UI_COLORS = {
    "bg": "#EEF2F7",
    "card": "#FFFFFF",
    "border": "#D4DCE6",
    "header_bg": "#1F3A5F",
    "header_fg": "#FFFFFF",
    "text": "#1E293B",
    "muted": "#64748B",
    "accent": "#2563EB",
    "start_bg": "#16A34A",
    "pause_bg": "#D97706",
    "reset_bg": "#DC2626",
    "disabled_bg": "#CBD5E1",
    "route_tint": "#EFF6FF",
    "route_track": "#CBD5E1",
    "bar_track": "#E2E8F0",
    "occ_ok": "#16A34A",
    "occ_busy": "#D97706",
    "occ_full": "#DC2626",
    "log_bg": "#F8FAFC",
}
