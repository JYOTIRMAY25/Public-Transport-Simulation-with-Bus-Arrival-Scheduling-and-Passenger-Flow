"""Pygame 2D graphics and simulation logic for Public Transport Simulation.

This module uses only Python's standard library and Pygame.
It can be run directly (`python simulation.py`) to preview the scene
or embedded inside the Tkinter window created by `main.py`.
"""

import math
import random
import pygame

import config


# ---------------------------------------------------------------------------
# Helper Functions
# ---------------------------------------------------------------------------
def format_clock(seconds):
    """Format elapsed simulation seconds as MM:SS."""
    total = max(0, int(seconds))
    minutes = total // 60
    secs = total % 60
    return f"{minutes:02d}:{secs:02d}"


def draw_rounded_rect(surface, color, rect, radius=6, width=0):
    """Draw a rounded rectangle with clean defaults."""
    pygame.draw.rect(surface, color, rect, width=width, border_radius=radius)


def draw_sky_gradient(surface, width, height):
    """Draw a smooth vertical sky gradient using three color stops."""
    top = config.COLORS["sky_top"]
    mid = config.COLORS["sky_mid"]
    bot = config.COLORS["sky_bottom"]
    mid_y = int(height * 0.55)

    for y in range(height):
        if y < mid_y:
            t = y / max(1, mid_y)
            c = tuple(int(top[i] + (mid[i] - top[i]) * t) for i in range(3))
        else:
            t = (y - mid_y) / max(1, height - mid_y)
            c = tuple(int(mid[i] + (bot[i] - mid[i]) * t) for i in range(3))
        pygame.draw.line(surface, c, (0, y), (width, y))


def draw_cloud(surface, x, y, scale=1.0):
    """Draw a soft layered cloud made from overlapping circles."""
    cx, cy = int(x), int(y)
    s = scale
    shadow = config.COLORS["cloud_shadow"]
    white = config.COLORS["cloud"]

    # Subtle bottom shadow
    pygame.draw.ellipse(
        surface, shadow, (cx - int(34 * s), cy + int(4 * s), int(86 * s), int(20 * s))
    )
    # Main fluffy puffs
    pygame.draw.circle(surface, white, (cx - int(16 * s), cy + int(2 * s)), int(16 * s))
    pygame.draw.circle(surface, white, (cx + int(4 * s), cy - int(8 * s)), int(22 * s))
    pygame.draw.circle(surface, white, (cx + int(26 * s), cy), int(18 * s))
    pygame.draw.circle(surface, white, (cx + int(40 * s), cy + int(6 * s)), int(12 * s))
    pygame.draw.rect(
        surface, white, (cx - int(16 * s), cy + int(2 * s), int(56 * s), int(16 * s))
    )


def draw_tree(surface, x, ground_y, scale=1.0):
    """Draw a simple leafy 2D tree with trunk and shaded canopy."""
    tx = int(x)
    trunk_w = max(6, int(10 * scale))
    trunk_h = int(28 * scale)
    trunk_rect = (tx - trunk_w // 2, ground_y - trunk_h, trunk_w, trunk_h)
    draw_rounded_rect(surface, config.COLORS["tree_trunk"], trunk_rect, radius=2)

    canopy_y = ground_y - trunk_h - int(10 * scale)
    dark = config.COLORS["tree_dark"]
    light = config.COLORS["tree_light"]

    pygame.draw.circle(surface, dark, (tx - int(11 * scale), canopy_y + 4), int(16 * scale))
    pygame.draw.circle(surface, dark, (tx + int(11 * scale), canopy_y + 4), int(16 * scale))
    pygame.draw.circle(surface, dark, (tx, canopy_y - int(8 * scale)), int(19 * scale))
    pygame.draw.circle(surface, light, (tx - int(4 * scale), canopy_y - int(12 * scale)), int(12 * scale))
    pygame.draw.circle(surface, light, (tx + int(8 * scale), canopy_y - int(2 * scale)), int(9 * scale))


def draw_lamp_post(surface, x, ground_y):
    """Draw a minimal street lamp along the sidewalk."""
    pole_color = config.COLORS["lamp_pole"]
    pygame.draw.rect(surface, pole_color, (x - 2, ground_y - 68, 4, 68))
    pygame.draw.rect(surface, pole_color, (x - 2, ground_y - 68, 16, 4))
    pygame.draw.ellipse(surface, config.COLORS["lamp_glow"], (x + 8, ground_y - 65, 10, 6))
    pygame.draw.rect(surface, pole_color, (x - 5, ground_y - 6, 10, 6))


# ---------------------------------------------------------------------------
# Passenger Class
# ---------------------------------------------------------------------------
class Passenger:
    """Represents a single cartoon passenger waiting, boarding, riding, or exiting."""

    def __init__(self, origin_stop, destination_stop, x, y):
        self.origin_stop = origin_stop
        self.destination_stop = destination_stop
        self.x = float(x)
        self.y = float(y)
        self.target_x = float(x)
        self.target_y = float(y)
        self.shirt_color = random.choice(config.PASSENGER_COLORS)
        self.skin_color = random.choice(config.SKIN_TONES)
        self.state = "waiting"   # "waiting", "boarding", "onboard", "exiting", "done"
        self.walk_phase = random.uniform(0.0, math.pi * 2)

    def update_walk(self, dt):
        """Walk smoothly toward (target_x, target_y). Returns True once arrived."""
        dx = self.target_x - self.x
        dy = self.target_y - self.y
        dist = math.hypot(dx, dy)
        step = config.WALK_SPEED * dt

        if dist <= max(1.5, step):
            self.x = self.target_x
            self.y = self.target_y
            return True

        self.x += (dx / dist) * step
        self.y += (dy / dist) * step
        self.walk_phase += dt * 11.0
        return False

    def draw(self, surface, font_tiny, show_dest=False):
        """Draw a simple, cute 2D standing/walking passenger."""
        px = int(self.x)
        py = int(self.y)
        is_walking = self.state in ("boarding", "exiting")
        swing = int(math.sin(self.walk_phase) * 3) if is_walking else 0
        bob = abs(swing) // 2

        # Soft ground shadow
        pygame.draw.ellipse(surface, (165, 172, 182), (px - 6, py + 7, 12, 4))

        # Legs
        leg_color = (56, 66, 80)
        pygame.draw.line(surface, leg_color, (px - 2, py), (px - 2 + swing, py + 8), 2)
        pygame.draw.line(surface, leg_color, (px + 2, py), (px + 2 - swing, py + 8), 2)

        # Shirt / torso
        draw_rounded_rect(surface, self.shirt_color, (px - 5, py - 11 - bob, 10, 12), radius=3)

        # Head
        pygame.draw.circle(surface, self.skin_color, (px, py - 15 - bob), 5)
        # Hair cap
        pygame.draw.arc(surface, (55, 45, 38), (px - 5, py - 20 - bob, 10, 8), 0, math.pi, 2)

        # Small colored destination stop number above waiting/boarding passengers
        if show_dest:
            dest_spec = config.STOP_DEFINITIONS[self.destination_stop]
            dest_color = dest_spec["color"]
            badge_y = py - 29 - bob
            pygame.draw.circle(surface, dest_color, (px, badge_y), 5)
            num_surf = font_tiny.render(str(self.destination_stop + 1), True, (255, 255, 255))
            surface.blit(num_surf, (px - num_surf.get_width() // 2, badge_y - num_surf.get_height() // 2))


# ---------------------------------------------------------------------------
# Bus Stop Class
# ---------------------------------------------------------------------------
class BusStop:
    """Represents one bus stop along the road."""

    def __init__(self, index, name, x, accent_color):
        self.index = index
        self.name = name
        self.x = x
        self.accent_color = accent_color

        # The bus stops so its sliding door aligns with the boarding marker.
        self.stop_bus_x = self.x + 18 - config.BUS_DOOR_OFFSET_X
        self.waiting_passengers = []
        self.last_arrival_time = None
        self.eta_seconds = 0.0

    @property
    def boarding_x(self):
        return self.x + 18

    @property
    def queue_start_x(self):
        return self.x - 44

    def queue_slot_position(self, slot_index):
        """Return (x, y) sidewalk position for the Nth waiting passenger."""
        spacing = 17
        px = self.x + 8 - slot_index * spacing
        py = config.SIDEWALK_BOTTOM_Y - 19
        return px, py

    def draw_road_bay(self, surface, font_tiny):
        """Draw the painted stop bay directly on the road surface."""
        bay_x = self.x - 88
        bay_w = 158
        bay_y = config.ROAD_TOP_Y + 2
        bay_h = config.ROAD_CENTER_Y - config.ROAD_TOP_Y - 4

        pygame.draw.rect(surface, config.COLORS["stop_bay"], (bay_x, bay_y, bay_w, bay_h))
        pygame.draw.rect(surface, config.COLORS["road_dash"], (bay_x, bay_y + 1, bay_w, bay_h - 2), 2)

        # Diagonal markings on left and right edges of bay
        for offset in (0, bay_w - 18):
            pygame.draw.line(
                surface,
                config.COLORS["road_dash"],
                (bay_x + offset, bay_y + bay_h - 2),
                (bay_x + offset + 18, bay_y + 2),
                2,
            )

        label = font_tiny.render("BUS STOP", True, (220, 226, 234))
        surface.blit(label, (bay_x + (bay_w - label.get_width()) // 2, bay_y + bay_h - 17))

    def draw_shelter(self, surface, font_small, font_tiny, is_bus_here=False):
        """Draw the bus shelter, bench, stop sign, and ETA board."""
        base_y = config.SIDEWALK_TOP_Y + 28
        sx = self.x - 56

        # Shelter shadow on sidewalk
        pygame.draw.ellipse(surface, (186, 192, 200), (sx - 4, base_y - 4, 108, 12))

        # Back glass panel
        draw_rounded_rect(surface, config.COLORS["shelter_glass"], (sx + 4, base_y - 52, 86, 48), radius=3)
        pygame.draw.rect(surface, config.COLORS["shelter_metal"], (sx + 4, base_y - 52, 86, 48), 2)

        # Subtle glass reflection stripe
        pygame.draw.line(surface, (238, 249, 255), (sx + 16, base_y - 49), (sx + 30, base_y - 7), 4)
        pygame.draw.line(surface, (238, 249, 255), (sx + 56, base_y - 49), (sx + 70, base_y - 7), 3)

        # Side pillars
        pygame.draw.rect(surface, config.COLORS["shelter_metal"], (sx + 2, base_y - 54, 5, 54))
        pygame.draw.rect(surface, config.COLORS["shelter_metal"], (sx + 87, base_y - 54, 5, 54))

        # Bench inside shelter
        draw_rounded_rect(surface, config.COLORS["shelter_bench"], (sx + 14, base_y - 18, 66, 6), radius=2)
        pygame.draw.rect(surface, config.COLORS["shelter_metal"], (sx + 20, base_y - 12, 4, 12))
        pygame.draw.rect(surface, config.COLORS["shelter_metal"], (sx + 70, base_y - 12, 4, 12))

        # Roof with stop accent stripe
        draw_rounded_rect(surface, config.COLORS["shelter_metal"], (sx - 4, base_y - 62, 102, 11), radius=4)
        pygame.draw.rect(surface, self.accent_color, (sx - 2, base_y - 56, 98, 4))

        # Stop name badge mounted on roof (centered over shelter with clean gap)
        name_text = f"Stop {self.index + 1}: {self.name}"
        name_surf = font_small.render(name_text, True, config.COLORS["text_light"])
        badge_w = name_surf.get_width() + 16
        badge_x = sx + 47 - badge_w // 2
        badge_y = base_y - 86
        draw_rounded_rect(surface, self.accent_color, (badge_x, badge_y, badge_w, 20), radius=6)
        surface.blit(name_surf, (badge_x + 8, badge_y + 2))

        # Signpost to the right of shelter with clear spacing
        pole_x = self.x + 60
        pole_top = base_y - 76
        pygame.draw.rect(surface, config.COLORS["shelter_metal"], (pole_x - 2, pole_top, 4, 76))
        pygame.draw.circle(surface, self.accent_color, (pole_x, pole_top), 12)
        pygame.draw.circle(surface, config.COLORS["sign_bg"], (pole_x, pole_top), 9)
        b_surf = font_small.render("B", True, self.accent_color)
        surface.blit(b_surf, (pole_x - b_surf.get_width() // 2, pole_top - b_surf.get_height() // 2))

        # Compact ETA & waiting badge attached to signpost with a small bracket
        board_x = pole_x + 10
        board_y = base_y - 60
        board_w = 58
        board_h = 34
        pygame.draw.rect(surface, config.COLORS["shelter_metal"], (pole_x, board_y + 10, 12, 3))
        pygame.draw.rect(surface, config.COLORS["shelter_metal"], (pole_x, board_y + 22, 12, 3))
        draw_rounded_rect(surface, config.COLORS["hud_bg"], (board_x, board_y, board_w, board_h), radius=5)

        if is_bus_here:
            eta_label = "HERE"
            eta_color = (120, 240, 160)
        else:
            eta_label = f"ETA {max(0, math.ceil(self.eta_seconds))}s"
            eta_color = (255, 224, 102)

        eta_surf = font_tiny.render(eta_label, True, eta_color)
        wait_surf = font_tiny.render(f"Wait: {len(self.waiting_passengers)}", True, (226, 234, 244))
        surface.blit(eta_surf, (board_x + (board_w - eta_surf.get_width()) // 2, board_y + 4))
        surface.blit(wait_surf, (board_x + (board_w - wait_surf.get_width()) // 2, board_y + 18))


# ---------------------------------------------------------------------------
# Bus Class
# ---------------------------------------------------------------------------
class Bus:
    """Represents the single animated city bus moving along the road."""

    def __init__(self):
        self.width = config.BUS_WIDTH
        self.height = config.BUS_HEIGHT
        self.y = config.BUS_Y
        self.capacity = config.BUS_CAPACITY
        self.reset()

    def reset(self):
        """Reset bus to starting position with empty passenger list."""
        self.x = config.BUS_START_X
        self.speed = 0.0
        self.wheel_angle = 0.0
        self.door_open = 0.0        # 0.0 = closed, 1.0 = fully open
        self.state = "ready"        # "ready", "moving", "stopped"
        self.next_stop_index = 0
        self.current_stop_index = None
        self.dwell_timer = 0.0
        self.passengers = []

    @property
    def door_x(self):
        return self.x + config.BUS_DOOR_OFFSET_X

    @property
    def door_y(self):
        return self.y + self.height - 6

    def draw(self, surface, font_small, font_tiny):
        """Draw the bus body, windows, rotating wheels, door, and passenger badge."""
        bx = int(self.x)
        by = int(self.y)
        bw = self.width
        bh = self.height

        # Ground shadow beneath the bus
        pygame.draw.ellipse(surface, (42, 47, 56), (bx + 6, by + bh - 8, bw - 12, 16))

        # Main rounded yellow bus body
        draw_rounded_rect(surface, config.COLORS["bus_body"], (bx, by, bw, bh - 4), radius=9)
        # Subtle lower trim shading
        draw_rounded_rect(surface, config.COLORS["bus_body_dark"], (bx + 2, by + bh - 16, bw - 4, 12), radius=5)
        # Bold navy route stripe with crisp onboard passenger count
        pygame.draw.rect(surface, config.COLORS["bus_stripe"], (bx + 2, by + 29, bw - 4, 12))
        count_text = f"ONBOARD: {len(self.passengers)}/{self.capacity}"
        count_surf = font_tiny.render(count_text, True, (255, 236, 153))
        surface.blit(count_surf, (bx + 52 - count_surf.get_width() // 2, by + 29))

        # Roof accent strip (destination box)
        draw_rounded_rect(surface, config.COLORS["bus_window_frame"], (bx + 36, by - 5, 58, 9), radius=3)
        route_surf = font_tiny.render("ROUTE 01", True, (255, 226, 110))
        surface.blit(route_surf, (bx + 65 - route_surf.get_width() // 2, by - 6))

        # Three passenger windows + tiny silhouettes for onboard passengers
        win_color = config.COLORS["bus_window"]
        win_frame = config.COLORS["bus_window_frame"]
        window_rects = [
            (bx + 10, by + 8, 26, 20),
            (bx + 41, by + 8, 26, 20),
            (bx + 72, by + 8, 24, 20),
        ]
        for w_idx, rect in enumerate(window_rects):
            draw_rounded_rect(surface, win_color, rect, radius=3)
            # Show onboard passengers sitting inside windows
            for seat in range(4):
                p_idx = w_idx * 4 + seat
                if p_idx < len(self.passengers):
                    pax = self.passengers[p_idx]
                    col = seat % 2
                    px = rect[0] + 8 + col * 10
                    py = rect[1] + (10 if seat < 2 else 12)
                    pygame.draw.circle(surface, pax.skin_color, (px, py - 2), 3)
                    pygame.draw.rect(surface, pax.shirt_color, (px - 3, py + 1, 6, 7), border_radius=2)
            # Diagonal window shine
            pygame.draw.line(
                surface, (238, 250, 255), (rect[0] + 4, rect[1] + 17), (rect[0] + 11, rect[1] + 3), 2
            )
            draw_rounded_rect(surface, win_frame, rect, radius=3, width=1)

        # Animated sliding door near front
        door_x = bx + 99
        door_y = by + 9
        door_w = 14
        door_h = 37
        # Dark interior visible when door opens
        draw_rounded_rect(surface, (44, 52, 62), (door_x, door_y, door_w, door_h), radius=2)
        half = door_w // 2
        slide = int(self.door_open * (half - 1))
        # Left & right sliding panels
        pygame.draw.rect(surface, config.COLORS["door_panel"], (door_x - slide, door_y + 1, half, door_h - 2))
        pygame.draw.rect(
            surface, config.COLORS["door_panel"], (door_x + half + slide, door_y + 1, half, door_h - 2)
        )
        pygame.draw.rect(surface, win_frame, (door_x, door_y, door_w, door_h), 1)

        # Front windshield
        windshield = (bx + 117, by + 8, 17, 21)
        draw_rounded_rect(surface, win_color, windshield, radius=3)
        pygame.draw.line(
            surface, (238, 250, 255), (windshield[0] + 3, windshield[1] + 18), (windshield[0] + 9, windshield[1] + 3), 2
        )
        draw_rounded_rect(surface, win_frame, windshield, radius=3, width=1)

        # Headlight (with subtle beam when moving)
        headlight_pos = (bx + bw - 3, by + 39)
        if self.state in ("moving", "stopped"):
            beam = pygame.Surface((48, 24), pygame.SRCALPHA)
            pygame.draw.polygon(beam, (255, 248, 170, 55), [(0, 8), (48, 0), (48, 24), (0, 16)])
            surface.blit(beam, (headlight_pos[0], headlight_pos[1] - 12))
        pygame.draw.circle(surface, config.COLORS["headlight"], headlight_pos, 4)

        # Brake / tail light (bright red when stopped at a stop)
        is_braking = self.state == "stopped"
        tail_color = config.COLORS["taillight_on"] if is_braking else config.COLORS["taillight_off"]
        pygame.draw.rect(surface, tail_color, (bx, by + 34, 4, 10), border_radius=1)

        # Two rotating wheels
        for wx in (bx + 28, bx + bw - 28):
            wy = by + bh - 5
            pygame.draw.circle(surface, config.COLORS["bus_tire"], (wx, wy), 12)
            pygame.draw.circle(surface, config.COLORS["bus_rim"], (wx, wy), 6)
            # Rotating spoke lines to make motion feel lively
            for spoke in range(2):
                ang = self.wheel_angle + spoke * (math.pi / 2)
                sx1 = wx + int(math.cos(ang) * 5)
                sy1 = wy + int(math.sin(ang) * 5)
                sx2 = wx - int(math.cos(ang) * 5)
                sy2 = wy - int(math.sin(ang) * 5)
                pygame.draw.line(surface, (95, 105, 120), (sx1, sy1), (sx2, sy2), 2)
            pygame.draw.circle(surface, config.COLORS["bus_tire"], (wx, wy), 2)


# ---------------------------------------------------------------------------
# Main Simulation Controller
# ---------------------------------------------------------------------------
class TransportSimulation:
    """Manages scenery, bus stops, the moving bus, and arrival scheduling."""

    def __init__(self):
        pygame.font.init()
        self.width = config.CANVAS_WIDTH
        self.height = config.CANVAS_HEIGHT
        self.surface = pygame.Surface((self.width, self.height))

        # Fonts (clean system-safe sans-serif via pygame.font.SysFont)
        self.font_title = pygame.font.SysFont("segoeui", 15, bold=True)
        self.font_small = pygame.font.SysFont("segoeui", 12, bold=True)
        self.font_tiny = pygame.font.SysFont("segoeui", 10, bold=True)

        # Pre-render static background once for fast frame drawing
        self.background = self._build_static_background()

        # Gently drifting clouds
        self.clouds = [
            {"x": 110.0, "y": 54, "scale": 1.0, "speed": 10.0},
            {"x": 360.0, "y": 82, "scale": 0.78, "speed": 7.5},
            {"x": 620.0, "y": 48, "scale": 1.15, "speed": 12.0},
            {"x": 850.0, "y": 98, "scale": 0.68, "speed": 6.5},
        ]

        # Three bus stops
        self.stops = [
            BusStop(idx, spec["name"], spec["x"], spec["color"])
            for idx, spec in enumerate(config.STOP_DEFINITIONS)
        ]

        # One moving bus
        self.bus = Bus()

        # Passenger animation lists & flow counters
        self.active_passengers = []   # Currently walking (boarding or exiting)
        self.total_boarded = 0
        self.total_exited = 0
        self.spawn_timer = 0.0
        self.action_timer = 0.0
        self.depart_timer = 0.0
        self.stop_exited_count = 0
        self.stop_boarded_count = 0
        self.stop_phase = "idle"      # "idle", "exiting", "boarding", "departing"

        # Loop geometry for accurate ETA calculation
        self.loop_left = -config.BUS_LOOP_MARGIN
        self.loop_right = self.width + config.BUS_LOOP_MARGIN
        self.loop_length = self.loop_right - self.loop_left

        # Simulation state
        self.sim_time = 0.0
        self.running = False
        self.paused = False
        self.status_message = "Ready — press Start"
        self.event_banner = ""
        self.event_banner_timer = 0.0
        self.activity_log = []
        self.log_version = 0
        self.logged_full_this_stop = False

        self.reset()

    def log_event(self, kind, message):
        """Append a timestamped event to the live activity log."""
        entry = (format_clock(self.sim_time), kind, message)
        self.activity_log.append(entry)
        if len(self.activity_log) > config.ACTIVITY_LOG_MAX_ITEMS:
            self.activity_log = self.activity_log[-config.ACTIVITY_LOG_MAX_ITEMS:]
        self.log_version += 1

    def _build_static_background(self):
        """Render the static road, sky, hills, buildings, and trees once."""
        bg = pygame.Surface((self.width, self.height))
        draw_sky_gradient(bg, self.width, config.SKY_BOTTOM_Y)

        # Warm sun with soft concentric glow
        sun_pos = (842, 66)
        pygame.draw.circle(bg, config.COLORS["sun_glow"], sun_pos, 42)
        pygame.draw.circle(bg, config.COLORS["sun_core"], sun_pos, 26)

        # Distant rolling green hills
        hill_far = config.COLORS["hill_far"]
        hill_near = config.COLORS["hill_near"]
        pygame.draw.ellipse(bg, hill_far, (-120, 175, 520, 190))
        pygame.draw.ellipse(bg, hill_far, (340, 165, 500, 210))
        pygame.draw.ellipse(bg, hill_far, (720, 180, 360, 190))

        pygame.draw.ellipse(bg, hill_near, (-80, 205, 420, 140))
        pygame.draw.ellipse(bg, hill_near, (460, 198, 480, 150))

        # Simple soft background buildings (minimal skyline, not a complex map)
        buildings = [
            (28, 72, 108, 0),
            (108, 54, 76, 1),
            (315, 62, 122, 2),
            (382, 48, 84, 3),
            (612, 66, 96, 1),
            (684, 52, 70, 0),
            (888, 58, 92, 2),
        ]
        palette = config.COLORS["building_palette"]
        win_color = config.COLORS["building_window"]
        for bx, bw, bh, c_idx in buildings:
            by = config.SIDEWALK_TOP_Y - bh
            draw_rounded_rect(bg, palette[c_idx], (bx, by, bw, bh + 4), radius=3)
            # Subtle roof cap
            pygame.draw.rect(bg, (148, 166, 184), (bx - 2, by, bw + 4, 5))
            # Simple window grid
            cols = max(2, (bw - 14) // 16)
            rows = max(2, (bh - 20) // 20)
            for r in range(rows):
                for c in range(cols):
                    wx = bx + 9 + c * 16
                    wy = by + 13 + r * 20
                    pygame.draw.rect(bg, win_color, (wx, wy, 9, 12), border_radius=1)

        # Decorative leafy trees along the sidewalk back edge
        trees = [
            (14, 0.85),
            (286, 1.05),
            (580, 0.92),
            (866, 1.0),
            (942, 0.78),
        ]
        for tx, tscale in trees:
            draw_tree(bg, tx, config.SIDEWALK_TOP_Y + 4, scale=tscale)

        # Sidewalk and curb
        pygame.draw.rect(
            bg,
            config.COLORS["sidewalk"],
            (0, config.SIDEWALK_TOP_Y, self.width, config.SIDEWALK_BOTTOM_Y - config.SIDEWALK_TOP_Y),
        )
        for sx in range(0, self.width, 48):
            pygame.draw.line(
                bg,
                config.COLORS["sidewalk_line"],
                (sx, config.SIDEWALK_TOP_Y),
                (sx - 8, config.SIDEWALK_BOTTOM_Y),
                2,
            )
        pygame.draw.rect(bg, config.COLORS["curb"], (0, config.SIDEWALK_BOTTOM_Y - 5, self.width, 5))

        # Street lamps placed neatly between stops
        for lx in (62, 336, 634, 916):
            draw_lamp_post(bg, lx, config.SIDEWALK_TOP_Y + 14)

        # Asphalt road
        road_h = config.ROAD_BOTTOM_Y - config.ROAD_TOP_Y
        pygame.draw.rect(bg, config.COLORS["road"], (0, config.ROAD_TOP_Y, self.width, road_h))

        # White top and bottom edge stripes
        pygame.draw.rect(bg, config.COLORS["road_stripe"], (0, config.ROAD_TOP_Y + 3, self.width, 3))
        pygame.draw.rect(bg, config.COLORS["road_stripe"], (0, config.ROAD_BOTTOM_Y - 6, self.width, 3))

        # Dashed amber center line
        for dx in range(10, self.width, 52):
            pygame.draw.rect(bg, config.COLORS["road_dash"], (dx, config.ROAD_CENTER_Y - 2, 28, 4))

        # Foreground grass strip
        grass_h = config.GRASS_BOTTOM_Y - config.ROAD_BOTTOM_Y
        pygame.draw.rect(bg, config.COLORS["grass"], (0, config.ROAD_BOTTOM_Y, self.width, grass_h))
        # Soft grass tufts for visual charm
        tuft_color = config.COLORS["grass_tuft"]
        for gx in range(24, self.width, 64):
            gy = config.ROAD_BOTTOM_Y + 16 + ((gx * 7) % 14)
            pygame.draw.line(bg, tuft_color, (gx, gy), (gx - 4, gy - 7), 2)
            pygame.draw.line(bg, tuft_color, (gx, gy), (gx + 1, gy - 9), 2)
            pygame.draw.line(bg, tuft_color, (gx, gy), (gx + 5, gy - 6), 2)

        return bg

    def _pick_destination(self, origin_stop):
        """Choose a random destination stop different from origin_stop."""
        choices = [i for i in range(len(self.stops)) if i != origin_stop]
        return random.choice(choices)

    def _add_waiting_passenger(self, stop):
        """Spawn a new waiting passenger at the back of a stop's queue."""
        if len(stop.waiting_passengers) >= config.MAX_WAITING_PER_STOP:
            return False
        slot = len(stop.waiting_passengers)
        px, py = stop.queue_slot_position(slot)
        dest = self._pick_destination(stop.index)
        pax = Passenger(stop.index, dest, px, py)
        stop.waiting_passengers.append(pax)
        return True

    def _realign_stop_queue(self, stop):
        """Shift remaining waiting passengers forward cleanly."""
        for slot, pax in enumerate(stop.waiting_passengers):
            tx, ty = stop.queue_slot_position(slot)
            pax.x = tx
            pax.y = ty
            pax.target_x = tx
            pax.target_y = ty

    def reset(self):
        """Reset simulation clock, bus, passengers, counters, and stop schedules."""
        self.sim_time = 0.0
        self.running = False
        self.paused = False
        self.bus.reset()
        self.bus.state = "ready"
        self.active_passengers.clear()
        self.total_boarded = 0
        self.total_exited = 0
        self.stop_exited_count = 0
        self.stop_boarded_count = 0
        self.stop_phase = "idle"
        self.action_timer = 0.0
        self.depart_timer = 0.0
        self.spawn_timer = random.uniform(config.SPAWN_INTERVAL_MIN, config.SPAWN_INTERVAL_MAX)
        self.status_message = "Ready — press Start"
        self.event_banner = ""
        self.event_banner_timer = 0.0
        self.activity_log.clear()
        self.logged_full_this_stop = False
        self.log_version += 1

        for idx, stop in enumerate(self.stops):
            stop.waiting_passengers.clear()
            stop.last_arrival_time = None
            for _ in range(config.INITIAL_WAITING_COUNTS[idx]):
                self._add_waiting_passenger(stop)

        self.update_etas()

    def start(self):
        """Start or resume the simulation."""
        self.running = True
        self.paused = False
        if self.bus.state == "ready":
            self.bus.state = "moving"
            target = self.stops[self.bus.next_stop_index].name
            self.status_message = f"Moving to {target}"

    def pause(self):
        """Pause the simulation while preserving all positions and times."""
        if self.running:
            self.paused = True
            self.status_message = "Paused"

    def get_passenger_stats(self):
        """Return live passenger counts and seat availability."""
        onboard = len(self.bus.passengers)
        waiting = sum(len(stop.waiting_passengers) for stop in self.stops)
        available = max(0, self.bus.capacity - onboard)
        return {
            "boarded": self.total_boarded,
            "exited": self.total_exited,
            "waiting": waiting,
            "onboard": onboard,
            "available": available,
            "capacity": self.bus.capacity,
            "is_full": onboard >= self.bus.capacity,
        }

    def get_route_progress(self):
        """Return normalized route position across Central -> Market -> Campus.

        `progress` is 0.0 at Central, 0.5 at Market, 1.0 at Campus.
        When the bus is looping back from Campus to Central, `wrapping` is True.
        """
        stop_positions = [s.stop_bus_x for s in self.stops]
        x0, x2 = stop_positions[0], stop_positions[-1]
        span = max(1.0, x2 - x0)

        if self.bus.state == "stopped" and self.bus.current_stop_index is not None:
            idx = self.bus.current_stop_index
            progress = idx / max(1, len(self.stops) - 1)
            return {
                "progress": progress,
                "current_stop_index": idx,
                "next_stop_index": (idx + 1) % len(self.stops),
                "is_stopped": True,
                "wrapping": False,
            }

        if x0 <= self.bus.x <= x2:
            progress = (self.bus.x - x0) / span
            wrapping = False
        else:
            # Approaching Central from either the right exit or left re-entry
            wrapping = self.bus.x > x2
            progress = 1.0 if wrapping else 0.0

        return {
            "progress": max(0.0, min(1.0, progress)),
            "current_stop_index": None,
            "next_stop_index": self.bus.next_stop_index,
            "is_stopped": False,
            "wrapping": wrapping,
        }

    def _distance_along_loop(self, from_x, to_x):
        """Forward distance along the left-to-right looping route."""
        dist = to_x - from_x
        if dist < 0:
            dist += self.loop_length
        return dist

    def _estimate_current_dwell_remaining(self):
        """Estimate remaining seconds before the bus leaves the current stop."""
        if self.bus.state != "stopped" or self.bus.current_stop_index is None:
            return 0.0
        stop = self.stops[self.bus.current_stop_index]
        to_exit = sum(
            1 for p in self.bus.passengers if p.destination_stop == stop.index
        )
        space_after_exit = self.bus.capacity - (len(self.bus.passengers) - to_exit)
        to_board = min(len(stop.waiting_passengers), max(0, space_after_exit))
        return max(0.4, (to_exit + to_board) * config.ACTION_INTERVAL + config.DEPART_PAUSE)

    def update_etas(self):
        """Compute estimated arrival time (seconds) for every bus stop."""
        total_stops = len(self.stops)
        for stop in self.stops:
            if self.bus.state == "stopped" and self.bus.current_stop_index == stop.index:
                stop.eta_seconds = 0.0
                continue

            if self.bus.state == "stopped" and self.bus.current_stop_index is not None:
                # Start AFTER the current stop so its dwell time is never double-counted
                eta = self._estimate_current_dwell_remaining()
                cursor_x = self.bus.x
                idx = (self.bus.current_stop_index + 1) % total_stops
            else:
                eta = 0.0
                cursor_x = self.bus.x
                idx = self.bus.next_stop_index

            for _ in range(total_stops):
                candidate = self.stops[idx]
                eta += self._distance_along_loop(cursor_x, candidate.stop_bus_x) / config.BUS_SPEED
                if idx == stop.index:
                    break
                eta += config.EST_DWELL_SECONDS
                cursor_x = candidate.stop_bus_x
                idx = (idx + 1) % total_stops

            stop.eta_seconds = max(0.0, eta)

    def _update_passengers(self, dt):
        """Animate walking passengers (boarding into the bus or exiting away)."""
        still_active = []
        for pax in self.active_passengers:
            arrived = pax.update_walk(dt)
            if pax.state == "boarding" and arrived:
                pax.state = "onboard"
                if len(self.bus.passengers) < self.bus.capacity:
                    self.bus.passengers.append(pax)
                    self.total_boarded += 1
                    self.stop_boarded_count += 1
                    origin_name = self.stops[pax.origin_stop].name
                    dest_name = self.stops[pax.destination_stop].name
                    self.log_event(
                        "board",
                        f"Boarded at {origin_name} → {dest_name} ({len(self.bus.passengers)}/{self.bus.capacity})",
                    )
            elif pax.state == "exiting" and arrived:
                pax.state = "done"
            else:
                still_active.append(pax)
        self.active_passengers = still_active

    def _update_spawning(self, dt):
        """Gradually add new waiting passengers at random stops."""
        self.spawn_timer -= dt
        if self.spawn_timer <= 0.0:
            self.spawn_timer = random.uniform(config.SPAWN_INTERVAL_MIN, config.SPAWN_INTERVAL_MAX)
            available = [
                s for s in self.stops
                if len(s.waiting_passengers) < config.MAX_WAITING_PER_STOP
                and not (self.bus.state == "stopped" and self.bus.current_stop_index == s.index)
            ]
            if available:
                self._add_waiting_passenger(random.choice(available))

    def _update_bus(self, dt):
        """Move the bus along the road and coordinate exiting & boarding at stops."""
        if self.bus.state == "moving":
            self.bus.door_open = max(0.0, self.bus.door_open - dt * 3.0)

            target_stop = self.stops[self.bus.next_stop_index]
            dist = target_stop.stop_bus_x - self.bus.x

            # Gentle slowdown as the bus nears the stop bay
            if 0 < dist < 55:
                self.bus.speed = max(42.0, config.BUS_SPEED * (dist / 55.0))
            else:
                self.bus.speed = config.BUS_SPEED

            move_step = self.bus.speed * dt

            if 0 <= dist <= move_step + 1.5:
                self.bus.x = target_stop.stop_bus_x
                self.bus.speed = 0.0
                self.bus.state = "stopped"
                self.bus.current_stop_index = target_stop.index
                target_stop.last_arrival_time = self.sim_time
                self.stop_exited_count = 0
                self.stop_boarded_count = 0
                self.logged_full_this_stop = False
                self.stop_phase = "exiting"
                self.action_timer = 0.25
                self.depart_timer = config.DEPART_PAUSE
                self.status_message = f"Stopped at {target_stop.name}"
                self.event_banner = f"Arrived at Stop {target_stop.index + 1}: {target_stop.name}"
                self.event_banner_timer = 2.4
                self.log_event(
                    "arrival",
                    f"Bus arrived at Stop {target_stop.index + 1}: {target_stop.name}",
                )
            else:
                self.bus.x += move_step
                self.bus.wheel_angle += move_step * 0.085
                if self.bus.x > self.loop_right:
                    self.bus.x = self.loop_left

        elif self.bus.state == "stopped":
            # Open the sliding door smoothly
            self.bus.door_open = min(1.0, self.bus.door_open + dt * 3.2)
            stop = self.stops[self.bus.current_stop_index]
            self.action_timer -= dt

            if self.stop_phase == "exiting":
                if self.action_timer <= 0.0:
                    match_idx = next(
                        (i for i, p in enumerate(self.bus.passengers) if p.destination_stop == stop.index),
                        None,
                    )
                    if match_idx is not None:
                        pax = self.bus.passengers.pop(match_idx)
                        pax.state = "exiting"
                        pax.x = self.bus.door_x
                        pax.y = config.SIDEWALK_BOTTOM_Y - 12
                        pax.target_x = self.bus.door_x + random.choice([58, 72, 86])
                        pax.target_y = config.SIDEWALK_TOP_Y + random.randint(14, 22)
                        self.active_passengers.append(pax)
                        self.total_exited += 1
                        self.stop_exited_count += 1
                        self.action_timer = config.ACTION_INTERVAL
                        self.status_message = f"Exiting at {stop.name}"
                        self.log_event(
                            "exit",
                            f"Exited at {stop.name} ({len(self.bus.passengers)}/{self.bus.capacity})",
                        )
                    else:
                        self.stop_phase = "boarding"
                        self.action_timer = 0.2

            elif self.stop_phase == "boarding":
                boarding_now = any(p.state == "boarding" for p in self.active_passengers)
                if self.action_timer <= 0.0:
                    pending_boarding = sum(1 for p in self.active_passengers if p.state == "boarding")
                    if stop.waiting_passengers and len(self.bus.passengers) + pending_boarding < self.bus.capacity:
                        pax = stop.waiting_passengers.pop(0)
                        pax.state = "boarding"
                        pax.target_x = self.bus.door_x
                        pax.target_y = config.SIDEWALK_BOTTOM_Y - 12
                        self.active_passengers.append(pax)
                        self._realign_stop_queue(stop)
                        self.action_timer = config.ACTION_INTERVAL
                        self.status_message = f"Boarding at {stop.name}"
                    elif not boarding_now:
                        if stop.waiting_passengers and len(self.bus.passengers) >= self.bus.capacity and not self.logged_full_this_stop:
                            self.logged_full_this_stop = True
                            self.log_event(
                                "full",
                                f"Bus FULL ({self.bus.capacity}/{self.bus.capacity}) at {stop.name}",
                            )
                        self.stop_phase = "departing"
                        self.depart_timer = config.DEPART_PAUSE

            elif self.stop_phase == "departing":
                self.depart_timer -= dt
                if self.depart_timer <= 0.0:
                    if self.stop_exited_count > 0 or self.stop_boarded_count > 0:
                        self.event_banner = (
                            f"{stop.name}: {self.stop_exited_count} exited, "
                            f"{self.stop_boarded_count} boarded"
                        )
                        self.event_banner_timer = 2.6
                    finished_idx = self.bus.current_stop_index
                    self.bus.current_stop_index = None
                    self.bus.next_stop_index = (finished_idx + 1) % len(self.stops)
                    self.bus.state = "moving"
                    self.stop_phase = "idle"
                    self.status_message = f"Moving to {self.stops[self.bus.next_stop_index].name}"

    def update(self, dt):
        """Advance simulation state by dt seconds."""
        if not self.paused:
            for cloud in self.clouds:
                cloud["x"] += cloud["speed"] * dt
                if cloud["x"] - 60 > self.width:
                    cloud["x"] = -60

        if not self.running or self.paused:
            return

        self.sim_time += dt
        if self.event_banner_timer > 0:
            self.event_banner_timer = max(0.0, self.event_banner_timer - dt)

        self._update_passengers(dt)
        self._update_spawning(dt)
        self._update_bus(dt)
        self.update_etas()

    def _draw_hud(self):
        """Draw a compact status bar overlay at the top of the Pygame canvas."""
        # Top-left status pill
        badge_color = config.COLORS["hud_bg"]
        draw_rounded_rect(self.surface, badge_color, (14, 12, 342, 30), radius=8)

        # Status dot color
        if self.paused:
            dot_color = config.COLORS["status_paused"]
        elif self.bus.state == "stopped":
            dot_color = config.COLORS["status_boarding"]
        elif self.bus.state == "moving":
            dot_color = config.COLORS["status_moving"]
        else:
            dot_color = (120, 180, 240)

        pygame.draw.circle(self.surface, dot_color, (30, 27), 5)
        hud_text = f"Time {format_clock(self.sim_time)}   |   {self.status_message}"
        hud_surf = self.font_small.render(hud_text, True, config.COLORS["text_light"])
        self.surface.blit(hud_surf, (43, 18))

        # Optional arrival notification banner (top-center)
        if self.event_banner_timer > 0 and self.event_banner:
            msg_surf = self.font_small.render(self.event_banner, True, config.COLORS["text_light"])
            bw = msg_surf.get_width() + 28
            bx = (self.width - bw) // 2
            by = 12
            draw_rounded_rect(self.surface, (34, 87, 154), (bx, by, bw, 28), radius=8)
            self.surface.blit(msg_surf, (bx + 14, by + 6))

    def render(self):
        """Draw one complete frame onto self.surface and return it."""
        self.surface.blit(self.background, (0, 0))

        # Animated drifting clouds
        for cloud in self.clouds:
            draw_cloud(self.surface, cloud["x"], cloud["y"], cloud["scale"])

        # Stop bays painted on the road
        for stop in self.stops:
            stop.draw_road_bay(self.surface, self.font_tiny)

        # Bus stop shelters and ETA boards
        for stop in self.stops:
            is_here = self.bus.state == "stopped" and self.bus.current_stop_index == stop.index
            stop.draw_shelter(self.surface, self.font_small, self.font_tiny, is_bus_here=is_here)

        # Waiting passengers queued at each bus stop
        for stop in self.stops:
            for pax in stop.waiting_passengers:
                pax.draw(self.surface, self.font_tiny, show_dest=True)

        # Active passengers walking onto or exiting from the bus
        for pax in self.active_passengers:
            pax.draw(self.surface, self.font_tiny, show_dest=(pax.state == "boarding"))

        # Moving bus
        self.bus.draw(self.surface, self.font_small, self.font_tiny)

        # Subtle HUD overlay
        self._draw_hud()

        return self.surface


if __name__ == "__main__":
    # Feature 3 standalone test: verify waiting, boarding, exiting, and ETA accuracy
    random.seed(42)
    pygame.init()
    sim = TransportSimulation()
    pygame.image.save(sim.render(), "step3_waiting.png")

    sim.start()
    captured_boarding = False
    captured_exiting = False

    for _ in range(900):  # up to 30 seconds of simulated time
        sim.update(1 / 30)
        if not captured_boarding and sim.bus.state == "stopped" and sim.bus.current_stop_index == 0 and sim.active_passengers:
            pygame.image.save(sim.render(), "step3_boarding.png")
            captured_boarding = True
        if not captured_exiting and sim.total_exited > 0 and sim.bus.state == "stopped":
            pygame.image.save(sim.render(), "step3_exiting.png")
            captured_exiting = True
        if captured_boarding and captured_exiting:
            break

    print(
        f"Summary at t={sim.sim_time:.1f}s | Onboard={len(sim.bus.passengers)}/{sim.bus.capacity} "
        f"| Boarded={sim.total_boarded} | Exited={sim.total_exited}"
    )
    for s in sim.stops:
        last_str = format_clock(s.last_arrival_time) if s.last_arrival_time is not None else "--:--"
        print(f"  Stop {s.index + 1} ({s.name}): Waiting={len(s.waiting_passengers)}, ETA={s.eta_seconds:.1f}s, Last={last_str}")
    pygame.quit()
