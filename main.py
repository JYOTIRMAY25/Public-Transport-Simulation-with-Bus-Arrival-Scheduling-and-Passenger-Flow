"""Main entry point for the Public Transport Simulation.

Combines a live Pygame 2D animation with a clean Tkinter interface
for Start, Pause, Reset controls, arrival scheduling, and passenger counts.

Run with:
    python main.py
"""

import math
import time
import tkinter as tk
import pygame

import config
from simulation import TransportSimulation, format_clock


def surface_to_photoimage(surface):
    """Convert a Pygame Surface into a Tkinter PhotoImage using only stdlib.

    Uses the simple binary PPM (P6) image header supported natively by Tkinter.
    """
    width, height = surface.get_size()
    rgb_bytes = pygame.image.tobytes(surface, "RGB")
    ppm_header = f"P6\n{width} {height}\n255\n".encode("ascii")
    return tk.PhotoImage(data=ppm_header + rgb_bytes)


class TransportApp:
    """Tkinter GUI wrapper around the Pygame TransportSimulation."""

    def __init__(self, root):
        self.root = root
        self.root.title("Public Transport Simulation — Bus Arrival Scheduling & Passenger Flow")
        self.root.configure(bg=config.UI_COLORS["bg"])
        self.root.resizable(False, False)

        # Initialize Pygame (no separate Pygame window is created)
        pygame.init()
        self.sim = TransportSimulation()
        self.current_photo = None
        self.last_log_version = -1
        self.last_frame_time = time.perf_counter()
        self.is_closing = False

        # Build Tkinter layout
        self._build_header()
        self._build_canvas_area()
        self._build_route_indicator()
        self._build_dashboard()

        # Draw initial frame and sync labels
        self._render_frame()
        self._update_dashboard()

        # Clean shutdown when the window X button is clicked
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        # Start the Tkinter animation loop (~30 FPS)
        self.frame_delay_ms = int(1000 / config.TARGET_FPS)
        self.root.after(self.frame_delay_ms, self._tick)

    def _build_header(self):
        """Top title banner."""
        header = tk.Frame(self.root, bg=config.UI_COLORS["header_bg"], pady=6, padx=14)
        header.pack(fill=tk.X)

        title = tk.Label(
            header,
            text="Public Transport Simulation",
            font=("Segoe UI", 15, "bold"),
            fg=config.UI_COLORS["header_fg"],
            bg=config.UI_COLORS["header_bg"],
        )
        title.pack(side=tk.LEFT)

        subtitle = tk.Label(
            header,
            text="Bus Arrival Scheduling & Passenger Flow",
            font=("Segoe UI", 10),
            fg="#CBD5E1",
            bg=config.UI_COLORS["header_bg"],
        )
        subtitle.pack(side=tk.LEFT, padx=(12, 0), pady=(3, 0))

    def _build_canvas_area(self):
        """Container displaying the live Pygame 2D surface."""
        wrapper = tk.Frame(
            self.root,
            bg=config.UI_COLORS["border"],
            padx=1,
            pady=1,
        )
        wrapper.pack(padx=14, pady=(8, 6))

        self.canvas_label = tk.Label(wrapper, bd=0, bg="#000000")
        self.canvas_label.pack()

    def _build_route_indicator(self):
        """Compact visual route bar connecting Central, Market, and Campus."""
        card = tk.Frame(
            self.root,
            bg=config.UI_COLORS["card"],
            highlightbackground=config.UI_COLORS["border"],
            highlightthickness=1,
            padx=12,
            pady=5,
        )
        card.pack(fill=tk.X, padx=14, pady=(0, 8))

        top_row = tk.Frame(card, bg=config.UI_COLORS["card"])
        top_row.pack(fill=tk.X)

        tk.Label(
            top_row,
            text="ROUTE MAP",
            font=("Segoe UI", 8, "bold"),
            fg=config.UI_COLORS["muted"],
            bg=config.UI_COLORS["card"],
        ).pack(side=tk.LEFT)

        self.route_status_lbl = tk.Label(
            top_row,
            text="Approaching Central",
            font=("Segoe UI", 8, "bold"),
            fg=config.UI_COLORS["accent"],
            bg=config.UI_COLORS["card"],
        )
        self.route_status_lbl.pack(side=tk.RIGHT)

        self.route_canvas = tk.Canvas(
            card,
            width=932,
            height=34,
            bg=config.UI_COLORS["card"],
            highlightthickness=0,
        )
        self.route_canvas.pack(fill=tk.X)

    def _update_route_indicator(self):
        """Redraw the visual route bar and highlight the bus's current location."""
        c = self.route_canvas
        c.delete("all")

        left_x = 120
        right_x = 770
        line_y = 14
        span = right_x - left_x
        stop_xs = [left_x, left_x + span // 2, right_x]

        info = self.sim.get_route_progress()
        progress = info["progress"]
        bus_x = left_x + int(progress * span)

        # Base gray track + blue completed track up to the bus
        c.create_line(left_x, line_y, right_x, line_y, fill=config.UI_COLORS["route_track"], width=5, capstyle=tk.ROUND)
        if bus_x > left_x:
            c.create_line(left_x, line_y, bus_x, line_y, fill=config.UI_COLORS["accent"], width=5, capstyle=tk.ROUND)

        # Subtle loop-back hint on the right side
        c.create_line(right_x + 18, line_y, right_x + 92, line_y, fill="#CBD5E1", width=2, dash=(4, 3), arrow=tk.LAST)
        loop_txt = "Looping to Central" if info["wrapping"] else "Next loop: Central"
        loop_col = config.UI_COLORS["accent"] if info["wrapping"] else config.UI_COLORS["muted"]
        c.create_text(right_x + 56, line_y + 15, text=loop_txt, font=("Segoe UI", 7), fill=loop_col)

        # Draw each stop node and label
        for idx, stop in enumerate(self.sim.stops):
            sx = stop_xs[idx]
            hex_color = "#%02x%02x%02x" % stop.accent_color
            is_active = info["is_stopped"] and info["current_stop_index"] == idx
            is_next = (not info["is_stopped"]) and info["next_stop_index"] == idx

            if is_active:
                # Highlight halo around the bus's current stop
                c.create_oval(sx - 13, line_y - 13, sx + 13, line_y + 13, fill=config.UI_COLORS["route_tint"], outline=hex_color, width=2)
                c.create_oval(sx - 7, line_y - 7, sx + 7, line_y + 7, fill=hex_color, outline="#FFFFFF", width=2)
            elif is_next:
                c.create_oval(sx - 9, line_y - 9, sx + 9, line_y + 9, fill="#FFFFFF", outline=hex_color, width=2)
                c.create_oval(sx - 4, line_y - 4, sx + 4, line_y + 4, fill=hex_color, outline="")
            else:
                c.create_oval(sx - 7, line_y - 7, sx + 7, line_y + 7, fill="#FFFFFF", outline=hex_color, width=2)

            label_color = config.UI_COLORS["text"] if (is_active or is_next) else config.UI_COLORS["muted"]
            label_weight = "bold" if (is_active or is_next) else "normal"
            c.create_text(
                sx,
                line_y + 17,
                text=f"Stop {idx + 1}: {stop.name}",
                font=("Segoe UI", 8, label_weight),
                fill=label_color,
            )

        # Draw moving bus marker badge along the route line
        marker_color = "#D97706" if info["is_stopped"] else config.UI_COLORS["header_bg"]
        c.create_rectangle(bus_x - 16, line_y - 9, bus_x + 16, line_y + 9, fill=marker_color, outline="#FFFFFF", width=2)
        c.create_text(bus_x, line_y, text="BUS", font=("Segoe UI", 7, "bold"), fill="#FFFFFF")

        # Update concise right-hand route location label
        if self.sim.paused:
            next_name = self.sim.stops[info["next_stop_index"]].name
            loc_text = f"Paused (next: {next_name})"
        elif not self.sim.running:
            loc_text = "Ready — starting before Central"
        elif info["is_stopped"]:
            cur_name = self.sim.stops[info["current_stop_index"]].name
            loc_text = f"At Stop {info['current_stop_index'] + 1}: {cur_name}"
        elif info["wrapping"]:
            loc_text = "Looping back to Stop 1: Central"
        else:
            next_name = self.sim.stops[info["next_stop_index"]].name
            loc_text = f"En route to Stop {info['next_stop_index'] + 1}: {next_name}"
        self.route_status_lbl.config(text=loc_text)

    def _build_dashboard(self):
        # Bottom Tkinter panel with controls, stats, occupancy, schedule, and log
        panel = tk.Frame(self.root, bg=config.UI_COLORS["bg"])
        panel.pack(fill=tk.X, padx=14, pady=(0, 8))

        # --- Left Column: Controls + Passenger Stats + Occupancy Bar ---
        left_col = tk.Frame(panel, bg=config.UI_COLORS["bg"])
        left_col.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 8))

        # Control buttons card
        ctrl_card = tk.Frame(
            left_col,
            bg=config.UI_COLORS["card"],
            highlightbackground=config.UI_COLORS["border"],
            highlightthickness=1,
            padx=8,
            pady=5,
        )
        ctrl_card.pack(fill=tk.X, pady=(0, 5))

        tk.Label(
            ctrl_card,
            text="CONTROLS",
            font=("Segoe UI", 7, "bold"),
            fg=config.UI_COLORS["muted"],
            bg=config.UI_COLORS["card"],
        ).pack(anchor="w", pady=(0, 3))

        btn_row = tk.Frame(ctrl_card, bg=config.UI_COLORS["card"])
        btn_row.pack(fill=tk.X)

        btn_style = {
            "font": ("Segoe UI", 9, "bold"),
            "fg": "#FFFFFF",
            "bd": 0,
            "padx": 12,
            "pady": 3,
            "cursor": "hand2",
            "activeforeground": "#FFFFFF",
        }

        self.start_btn = tk.Button(
            btn_row,
            text="Start",
            bg=config.UI_COLORS["start_bg"],
            activebackground="#15803D",
            command=self.on_start,
            **btn_style,
        )
        self.start_btn.pack(side=tk.LEFT, padx=(0, 8))

        self.pause_btn = tk.Button(
            btn_row,
            text="Pause",
            bg=config.UI_COLORS["pause_bg"],
            activebackground="#B45309",
            command=self.on_pause,
            **btn_style,
        )
        self.pause_btn.pack(side=tk.LEFT, padx=(0, 8))

        self.reset_btn = tk.Button(
            btn_row,
            text="Reset",
            bg=config.UI_COLORS["reset_bg"],
            activebackground="#B91C1C",
            command=self.on_reset,
            **btn_style,
        )
        self.reset_btn.pack(side=tk.LEFT)

        # Stats grid card (compact 5-metric passenger summary + sim time)
        stats_card = tk.Frame(
            left_col,
            bg=config.UI_COLORS["card"],
            highlightbackground=config.UI_COLORS["border"],
            highlightthickness=1,
            padx=8,
            pady=5,
        )
        stats_card.pack(fill=tk.X)

        tk.Label(
            stats_card,
            text="PASSENGER STATISTICS",
            font=("Segoe UI", 7, "bold"),
            fg=config.UI_COLORS["muted"],
            bg=config.UI_COLORS["card"],
        ).grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 2))

        self.stat_boarded = self._make_stat_tile(stats_card, "BOARDED", "0", 1, 0)
        self.stat_exited = self._make_stat_tile(stats_card, "EXITED", "0", 1, 1)
        self.stat_waiting = self._make_stat_tile(stats_card, "WAITING", "0", 1, 2)
        self.stat_onboard = self._make_stat_tile(
            stats_card, "ONBOARD", f"0/{config.BUS_CAPACITY}", 2, 0
        )
        self.stat_time = self._make_stat_tile(stats_card, "SIM TIME", "00:00", 2, 1)
        self.stat_available = self._make_stat_tile(
            stats_card, "FREE SEATS", str(config.BUS_CAPACITY), 2, 2
        )

        # Bus occupancy indicator card (occupied / available seats + FULL badge)
        occ_card = tk.Frame(
            left_col,
            bg=config.UI_COLORS["card"],
            highlightbackground=config.UI_COLORS["border"],
            highlightthickness=1,
            padx=8,
            pady=5,
        )
        occ_card.pack(fill=tk.X, pady=(5, 0))

        occ_top = tk.Frame(occ_card, bg=config.UI_COLORS["card"])
        occ_top.pack(fill=tk.X, pady=(0, 3))

        tk.Label(
            occ_top,
            text="BUS OCCUPANCY",
            font=("Segoe UI", 7, "bold"),
            fg=config.UI_COLORS["muted"],
            bg=config.UI_COLORS["card"],
        ).pack(side=tk.LEFT)

        self.occ_status_badge = tk.Label(
            occ_top,
            text="AVAILABLE",
            font=("Segoe UI", 7, "bold"),
            fg="#FFFFFF",
            bg=config.UI_COLORS["occ_ok"],
            padx=6,
            pady=0,
        )
        self.occ_status_badge.pack(side=tk.RIGHT)

        self.occ_canvas = tk.Canvas(
            occ_card,
            width=220,
            height=10,
            bg=config.UI_COLORS["card"],
            highlightthickness=0,
        )
        self.occ_canvas.pack(fill=tk.X, pady=(0, 2))

        self.occ_detail_lbl = tk.Label(
            occ_card,
            text=f"Occupied: 0 / {config.BUS_CAPACITY}   •   Available: {config.BUS_CAPACITY}",
            font=("Segoe UI", 7),
            fg=config.UI_COLORS["text"],
            bg=config.UI_COLORS["card"],
        )
        self.occ_detail_lbl.pack(anchor="w")

        # --- Middle Column: Bus Arrival Schedule Table ---
        sched_card = tk.Frame(
            panel,
            bg=config.UI_COLORS["card"],
            highlightbackground=config.UI_COLORS["border"],
            highlightthickness=1,
            padx=10,
            pady=6,
        )
        sched_card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        header_row = tk.Frame(sched_card, bg=config.UI_COLORS["card"])
        header_row.pack(fill=tk.X, pady=(0, 4))

        tk.Label(
            header_row,
            text="BUS ARRIVAL SCHEDULE",
            font=("Segoe UI", 7, "bold"),
            fg=config.UI_COLORS["muted"],
            bg=config.UI_COLORS["card"],
        ).pack(side=tk.LEFT)

        self.status_badge = tk.Label(
            header_row,
            text="Ready",
            font=("Segoe UI", 8, "bold"),
            fg=config.UI_COLORS["accent"],
            bg=config.UI_COLORS["card"],
        )
        self.status_badge.pack(side=tk.RIGHT)

        table = tk.Frame(sched_card, bg=config.UI_COLORS["card"])
        table.pack(fill=tk.X)

        columns = [
            ("Bus Stop", 13, "w"),
            ("Wait", 5, "center"),
            ("ETA", 8, "center"),
            ("Sched", 7, "center"),
            ("Last", 7, "center"),
        ]

        for col_idx, (heading, col_w, anchor) in enumerate(columns):
            lbl = tk.Label(
                table,
                text=heading,
                font=("Segoe UI", 8, "bold"),
                fg=config.UI_COLORS["muted"],
                bg="#F1F5F9",
                anchor=anchor,
                padx=5,
                pady=4,
                width=col_w,
            )
            lbl.grid(row=0, column=col_idx, sticky="ew", padx=(0, 2), pady=(0, 2))
            table.grid_columnconfigure(col_idx, weight=1 if col_idx == 0 else 0)

        self.stop_rows = []
        for idx, stop in enumerate(self.sim.stops):
            r = idx + 1
            hex_color = "#%02x%02x%02x" % stop.accent_color
            name_cell = tk.Frame(table, bg=config.UI_COLORS["card"])
            name_cell.grid(row=r, column=0, sticky="ew", padx=(0, 2), pady=3)

            dot = tk.Canvas(
                name_cell, width=10, height=10, bg=config.UI_COLORS["card"], highlightthickness=0
            )
            dot.create_oval(1, 1, 9, 9, fill=hex_color, outline="")
            dot.pack(side=tk.LEFT, padx=(4, 5))

            tk.Label(
                name_cell,
                text=f"Stop {idx + 1}: {stop.name}",
                font=("Segoe UI", 9, "bold"),
                fg=config.UI_COLORS["text"],
                bg=config.UI_COLORS["card"],
            ).pack(side=tk.LEFT)

            wait_lbl = tk.Label(
                table,
                text="0",
                font=("Segoe UI", 9, "bold"),
                fg=config.UI_COLORS["text"],
                bg=config.UI_COLORS["card"],
                pady=3,
            )
            wait_lbl.grid(row=r, column=1, sticky="ew", padx=(0, 2))

            eta_lbl = tk.Label(
                table,
                text="--",
                font=("Segoe UI", 9, "bold"),
                fg="#B45309",
                bg=config.UI_COLORS["card"],
                pady=3,
            )
            eta_lbl.grid(row=r, column=2, sticky="ew", padx=(0, 2))

            sched_lbl = tk.Label(
                table,
                text="--:--",
                font=("Segoe UI", 9),
                fg=config.UI_COLORS["text"],
                bg=config.UI_COLORS["card"],
                pady=3,
            )
            sched_lbl.grid(row=r, column=3, sticky="ew", padx=(0, 2))

            last_lbl = tk.Label(
                table,
                text="--:--",
                font=("Segoe UI", 9),
                fg=config.UI_COLORS["muted"],
                bg=config.UI_COLORS["card"],
                pady=3,
            )
            last_lbl.grid(row=r, column=4, sticky="ew")

            self.stop_rows.append(
                {
                    "wait": wait_lbl,
                    "eta": eta_lbl,
                    "sched": sched_lbl,
                    "last": last_lbl,
                }
            )

        # Tiny legend note at bottom of schedule card
        legend = tk.Label(
            sched_card,
            text="Tip: Colored circle above waiting riders = destination stop (1, 2, or 3).",
            font=("Segoe UI", 7),
            fg=config.UI_COLORS["muted"],
            bg=config.UI_COLORS["card"],
        )
        legend.pack(anchor="w", pady=(6, 0))

        # --- Right Column: Live Activity Log Card (compact, scrollable) ---
        log_card = tk.Frame(
            panel,
            bg=config.UI_COLORS["card"],
            highlightbackground=config.UI_COLORS["border"],
            highlightthickness=1,
            padx=8,
            pady=6,
            width=268,
        )
        log_card.pack(side=tk.LEFT, fill=tk.Y, padx=(8, 0))
        log_card.pack_propagate(False)

        tk.Label(
            log_card,
            text="LIVE ACTIVITY LOG",
            font=("Segoe UI", 7, "bold"),
            fg=config.UI_COLORS["muted"],
            bg=config.UI_COLORS["card"],
        ).pack(anchor="w", pady=(0, 3))

        log_frame = tk.Frame(log_card, bg=config.UI_COLORS["log_bg"])
        log_frame.pack(fill=tk.BOTH, expand=True)

        scrollbar = tk.Scrollbar(log_frame, orient=tk.VERTICAL)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.log_text = tk.Text(
            log_frame,
            height=7,
            width=30,
            wrap=tk.WORD,
            font=("Segoe UI", 8),
            bg=config.UI_COLORS["log_bg"],
            fg=config.UI_COLORS["text"],
            bd=0,
            padx=6,
            pady=4,
            state=tk.DISABLED,
            yscrollcommand=scrollbar.set,
        )
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.log_text.yview)

        self.log_text.tag_config("time", foreground="#64748B", font=("Segoe UI", 8, "bold"))
        self.log_text.tag_config("arrival", foreground="#1D4ED8")
        self.log_text.tag_config("board", foreground="#15803D")
        self.log_text.tag_config("exit", foreground="#B45309")
        self.log_text.tag_config("full", foreground="#DC2626", font=("Segoe UI", 8, "bold"))
        self.log_text.tag_config("info", foreground="#64748B")

    def _make_stat_tile(self, parent, label_text, initial_val, row, col):
        """Create a compact metric tile inside the stats card."""
        tile = tk.Frame(parent, bg="#F8FAFC", padx=6, pady=2)
        tile.grid(row=row, column=col, sticky="ew", padx=2, pady=1)
        parent.grid_columnconfigure(col, weight=1, uniform="stats")

        tk.Label(
            tile,
            text=label_text,
            font=("Segoe UI", 6, "bold"),
            fg=config.UI_COLORS["muted"],
            bg="#F8FAFC",
        ).pack(anchor="w")

        val_lbl = tk.Label(
            tile,
            text=initial_val,
            font=("Segoe UI", 10, "bold"),
            fg=config.UI_COLORS["text"],
            bg="#F8FAFC",
        )
        val_lbl.pack(anchor="w")
        return val_lbl

    def _sync_button_states(self):
        """Enable or disable Start and Pause buttons based on run state."""
        if self.sim.running and not self.sim.paused:
            self.start_btn.config(state=tk.DISABLED, bg=config.UI_COLORS["disabled_bg"])
            self.pause_btn.config(state=tk.NORMAL, bg=config.UI_COLORS["pause_bg"])
        else:
            label = "Resume" if self.sim.paused else "Start"
            self.start_btn.config(text=label, state=tk.NORMAL, bg=config.UI_COLORS["start_bg"])
            self.pause_btn.config(state=tk.DISABLED, bg=config.UI_COLORS["disabled_bg"])

    def on_start(self):
        """Start or resume the simulation."""
        self.sim.start()
        self.last_frame_time = time.perf_counter()
        self._sync_button_states()

    def on_pause(self):
        """Pause the simulation."""
        self.sim.pause()
        self._sync_button_states()
        self._update_dashboard()

    def on_reset(self):
        """Reset simulation back to initial state."""
        self.sim.reset()
        self._sync_button_states()
        self._render_frame()
        self._update_dashboard()

    def _render_frame(self):
        """Render the Pygame scene and display it inside the Tkinter label."""
        surface = self.sim.render()
        self.current_photo = surface_to_photoimage(surface)
        self.canvas_label.config(image=self.current_photo)

    def _update_occupancy_indicator(self, stats):
        """Update the seat occupancy bar, counts, and AVAILABLE/BUSY/FULL badge."""
        onboard = stats["onboard"]
        available = stats["available"]
        capacity = stats["capacity"]
        ratio = onboard / max(1, capacity)

        if stats["is_full"]:
            color = config.UI_COLORS["occ_full"]
            badge_text = "FULL"
        elif ratio >= 0.7:
            color = config.UI_COLORS["occ_busy"]
            badge_text = "BUSY"
        else:
            color = config.UI_COLORS["occ_ok"]
            badge_text = "AVAILABLE"

        self.occ_status_badge.config(text=badge_text, bg=color)
        self.occ_detail_lbl.config(
            text=f"Occupied: {onboard} / {capacity}   •   Available: {available}"
        )

        c = self.occ_canvas
        c.delete("all")
        w = max(220, int(c.winfo_width()) if c.winfo_width() > 20 else 260)
        h = 12
        # Background track
        c.create_rectangle(0, 1, w, h - 1, fill=config.UI_COLORS["bar_track"], outline="")
        # Filled seat bar
        fill_w = int(w * min(1.0, ratio))
        if fill_w > 0:
            c.create_rectangle(0, 1, fill_w, h - 1, fill=color, outline="")
        # Subtle seat dividers for each of the 12 seats
        for i in range(1, capacity):
            dx = int(w * (i / capacity))
            c.create_line(dx, 1, dx, h - 1, fill="#FFFFFF", width=1)

    def _update_dashboard(self):
        """Refresh all Tkinter counters and schedule table labels."""
        self._sync_button_states()
        stats = self.sim.get_passenger_stats()
        self.stat_time.config(text=format_clock(self.sim.sim_time))
        self.stat_onboard.config(text=f"{stats['onboard']}/{stats['capacity']}")
        self.stat_boarded.config(text=str(stats["boarded"]))
        self.stat_exited.config(text=str(stats["exited"]))
        self.stat_waiting.config(text=str(stats["waiting"]))
        self.stat_available.config(text=str(stats["available"]))
        self.status_badge.config(text=self.sim.status_message)
        self._update_occupancy_indicator(stats)
        self._update_route_indicator()
        self._update_activity_log()

    def _update_activity_log(self):
        """Refresh the live activity log widget only when new events arrive."""
        if self.sim.log_version == self.last_log_version:
            return
        self.last_log_version = self.sim.log_version

        self.log_text.config(state=tk.NORMAL)
        self.log_text.delete("1.0", tk.END)

        if not self.sim.activity_log:
            self.log_text.insert(tk.END, "Simulation ready — press Start.", "info")
        else:
            for idx, (ts, kind, msg) in enumerate(self.sim.activity_log):
                prefix = "\n" if idx > 0 else ""
                self.log_text.insert(tk.END, f"{prefix}[{ts}] ", "time")
                self.log_text.insert(tk.END, msg, kind if kind in ("arrival", "board", "exit", "full") else "info")
            self.log_text.see(tk.END)

        self.log_text.config(state=tk.DISABLED)

        for idx, stop in enumerate(self.sim.stops):
            row = self.stop_rows[idx]
            row["wait"].config(text=str(len(stop.waiting_passengers)))

            is_here = self.sim.bus.state == "stopped" and self.sim.bus.current_stop_index == idx
            if is_here:
                row["eta"].config(text="At Stop", fg="#15803D")
                row["sched"].config(text="Now")
            else:
                eta_int = max(0, math.ceil(stop.eta_seconds))
                row["eta"].config(text=f"in {eta_int}s", fg="#B45309")
                row["sched"].config(text=format_clock(self.sim.sim_time + stop.eta_seconds))

            last_text = format_clock(stop.last_arrival_time) if stop.last_arrival_time is not None else "--:--"
            row["last"].config(text=last_text)

    def _tick(self):
        """Main loop scheduled via Tkinter's after()."""
        if self.is_closing:
            return

        now = time.perf_counter()
        # Cap dt so dragging the window never causes a huge bus jump
        dt = min(0.08, max(0.001, now - self.last_frame_time))
        self.last_frame_time = now

        self.sim.update(dt)
        self._render_frame()
        self._update_dashboard()

        self.root.after(self.frame_delay_ms, self._tick)

    def on_close(self):
        """Cleanly shut down Pygame and destroy the Tkinter window."""
        self.is_closing = True
        pygame.quit()
        self.root.destroy()


def main():
    root = tk.Tk()
    TransportApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
