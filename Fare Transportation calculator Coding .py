"""
RouteFinder Jamaica - CustomTkinter desktop prototype
-----------------------------------------------------
Features:
- Create account / sign in (SQLite + PBKDF2 password hashing)
- Search origin and destination using HERE Geocoding & Search
- Calculate traffic-aware fast routes and a shortest-distance route
- Request HERE traffic incidents (accidents, jams, closures, roadworks, etc.)
- Display route alternatives, distance, ETA and estimated fares
- Map routes and incident markers
- Save journey searches in a local SQLite history

Install:
    pip install customtkinter requests tkintermapview flexpolyline

Install:
    pip install googlemaps
    
Install:
    pip install polyline
    
Run:
    python routefinder_jamaica.py

"""

import os
import math
import sqlite3
import hashlib
import secrets
import threading
from datetime import datetime
from tkinter import messagebox

import requests
import customtkinter as ctk
import tkintermapview
import flexpolyline
import polyline

import googlemaps
import gmplot
import sys
import os
from datetime import datetime

def main():
    # --- Step 1: API Key ---
    API_KEY = "AIzaSyAaNOTD7aIqIqhDBNiSp0Bn9Ga-zqONJhc"
    if not API_KEY.strip():
        print("Error: Please provide a valid Google Maps API key.")
        sys.exit(1)

    # --- Step 2: Initialize Google Maps client ---
    try:
        gmaps = googlemaps.Client(key=AIzaSyAaNOTD7aIqIqhDBNiSp0Bn9Ga-zqONJhc)
    except Exception as e:
        print(f"Error initializing Google Maps client: {e}")
        sys.exit(1)

    # --- Step 3: Get multiple locations ---
    print("Enter locations (at least 2). Press Enter after each. Type 'done' when finished:")
    locations = []
    while True:
        loc = input("> ").strip()
        if loc.lower() == "done":
            break
        if loc:
            locations.append(loc)

    if len(locations) < 2:
        print("Error: You must enter at least two locations.")
        sys.exit(1)

    # --- Step 4: Geocode all locations ---
    coords = []
    for loc in locations:
        try:
            geocode_result = gmaps.geocode(loc)
            if not geocode_result:
                print(f"No results found for '{loc}'. Skipping.")
                continue
            lat = geocode_result[0]['geometry']['location']['lat']
            lng = geocode_result[0]['geometry']['location']['lng']
            coords.append((lat, lng))
            print(f"Coordinates for '{loc}': {lat}, {lng}")
        except Exception as e:
            print(f"Error geocoding '{loc}': {e}")

    if len(coords) < 2:
        print("Error: Not enough valid locations to plot a route.")
        sys.exit(1)

    # --- Step 5: Get directions ---
    try:
        directions_result = gmaps.directions(
            locations[0],
            locations[-1],
            waypoints=locations[1:-1],
            mode="driving",
            departure_time=datetime.now()
        )
    except Exception as e:
        print(f"Error fetching directions: {e}")
        sys.exit(1)

    # --- Step 6: Extract route path ---
    route_path = []
    try:
        for step in directions_result[0]['legs']:
            for s in step['steps']:
                polyline = s['polyline']['points']
                route_path.extend(gmaps.decode_polyline(polyline))
    except Exception as e:
        print(f"Error decoding route: {e}")
        sys.exit(1)

    # --- Step 7: Plot map ---
    try:
        # Center map at first location
        gmap = gmplot.GoogleMapPlotter(coords[0][0], coords[0][1], 13)

        # Add markers for all locations
        for lat, lng in coords:
            gmap.marker(lat, lng)

        # Draw route
        route_latitudes = [p['lat'] for p in route_path]
        route_longitudes = [p['lng'] for p in route_path]
        gmap.plot(route_latitudes, route_longitudes, 'blue', edge_width=3)

        # Save map
        gmap.draw("route_map.html")
        print("Route map saved as 'route_map.html'. Open it in your browser.")
    except Exception as e:
        print(f"Error creating map: {e}")
        sys.exit(1)

def main():
    try:
        initialize_database()
        login = LoginWindow()
        login.mainloop()
    except sqlite3.Error as error:
        messagebox.showerror(
            "Database Error",
            f"Unable to start the application: {error}"
        )


if __name__ == "__main__":
    main()


# ----------------------------- CONFIGURATION -----------------------------

APP_NAME = "RouteFinder Jamaica"
DB_FILE = "routefinder_users.db"
# GOOGLE MAPS API CONFIGURATION

GOOGLE_GEOCODING_URL = (
    "https://maps.googleapis.com/maps/api/geocode/json"
)

GOOGLE_ROUTES_URL = (
    "https://routes.googleapis.com/directions/v2:computeRoutes"
)

GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY", "")

FARE_SETTINGS = {
    " JUTC Bus (estimated)": {"base": 100, "minimum": 100},
    "Route taxi (estimated)": {"base": 150, "minimum": 150},
    "Coaster Bus (estimated)": {"base": 150, "minimum": 150},
    "Private taxi (estimated)": {"base": 500, "minimum": 500},
}

COLORS = {
    "background": "#F4F7FB",
    "panel": "#FFFFFF",
    "primary": "#3978C5",
    "primary_hover": "#2D65A8",
    "text": "#243247",
    "muted": "#718096",
    "border": "#E1E8F0",
    "success": "#27845B",
    "warning": "#C58A25",
    "danger": "#C34E55",
    "soft_blue": "#EAF2FC",
    "soft_green": "#EAF6EF",
    "soft_yellow": "#FFF6E5",
    "soft_red": "#FCEEEF",
}

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


# ----------------------------- DATABASE / ACCOUNTS -----------------------------

def db_connect():
    return sqlite3.connect(DB_FILE)


def initialize_database():
    with db_connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                salt BLOB NOT NULL,
                password_hash BLOB NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS journeys (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                origin TEXT NOT NULL,
                destination TEXT NOT NULL,
                searched_at TEXT NOT NULL
            )
        """)


def password_digest(password: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 240_000)


def create_account(username: str, password: str):
    username = username.strip()
    if len(username) < 3:
        raise ValueError("Username must contain at least 3 characters.")
    if len(password) < 8:
        raise ValueError("Password must contain at least 8 characters.")

    salt = secrets.token_bytes(16)
    digest = password_digest(password, salt)
    try:
        with db_connect() as conn:
            conn.execute(
                "INSERT INTO users(username, salt, password_hash, created_at) VALUES (?, ?, ?, ?)",
                (username, salt, digest, datetime.now().isoformat(timespec="seconds"))
            )
    except sqlite3.IntegrityError:
        raise ValueError("That username already exists. Please choose another.")


def verify_login(username: str, password: str) -> bool:
    with db_connect() as conn:
        row = conn.execute(
            "SELECT salt, password_hash FROM users WHERE username = ?",
            (username.strip(),)
        ).fetchone()
    if not row:
        return False
    salt, saved_hash = row
    return secrets.compare_digest(password_digest(password, salt), saved_hash)


def save_journey(username: str, origin: str, destination: str):
    with db_connect() as conn:
        conn.execute(
            "INSERT INTO journeys(username, origin, destination, searched_at) VALUES (?, ?, ?, ?)",
            (username, origin, destination, datetime.now().strftime("%Y-%m-%d %H:%M"))
        )


def get_history(username: str):
    with db_connect() as conn:
        return conn.execute(
            """SELECT origin, destination, searched_at FROM journeys
               WHERE username = ? ORDER BY id DESC LIMIT 30""",
            (username,)
        ).fetchall()


# ----------------------------- GOOGLE MAPS API HELPERS -----------------------------

def google_geocode(query: str, api_key: str):
    """Convert a location name into latitude and longitude."""

    if not query.strip():
        raise ValueError("Location cannot be empty.")

    response = requests.get(
        GOOGLE_GEOCODING_URL,
        params={
            "address": query,
            "key": api_key
        },
        timeout=20
    )

    response.raise_for_status()
    data = response.json()

    if data.get("status") != "OK":
        raise ValueError(
            f"Google Geocoding error: {data.get('status')}"
        )

    location = data["results"][0]["geometry"]["location"]

    return {
        "lat": location["lat"],
        "lng": location["lng"]
    }


def get_route(origin, destination, api_key,
              travel_mode="DRIVE", alternatives=False):

    """Calculate routes using Google Maps Routes API."""

    if not api_key.strip():
        raise ValueError("Google Maps API key is missing.")

    request_data = {
        "origin": {
            "location": {
                "latLng": {
                    "latitude": origin["lat"],
                    "longitude": origin["lng"]
                }
            }
        },

        "destination": {
            "location": {
                "latLng": {
                    "latitude": destination["lat"],
                    "longitude": destination["lng"]
                }
            }
        },

        "travelMode": travel_mode,
        "computeAlternativeRoutes": alternatives,
        "languageCode": "en",
        "units": "METRIC"
    }

    # Traffic-aware routing is supported for driving.
    if travel_mode == "DRIVE":
        request_data["routingPreference"] = "TRAFFIC_AWARE"

    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": api_key,
        "X-Goog-FieldMask": (
            "routes.duration,"
            "routes.distanceMeters,"
            "routes.polyline.encodedPolyline,"
            "routes.travelAdvisory"
        )
    }

    response = requests.post(
        GOOGLE_ROUTES_URL,
        json=request_data,
        headers=headers,
        timeout=35
    )

    response.raise_for_status()

    data = response.json()

    if not data.get("routes"):
        raise ValueError("Google Maps did not return a route.")

    return data["routes"]

def get_traffic_info(origin, destination, api_key):
    """Retrieve Google traffic speed information along a driving route."""

    request_data = {
        "origin": {
            "location": {
                "latLng": {
                    "latitude": origin["lat"],
                    "longitude": origin["lng"]
                }
            }
        },
        "destination": {
            "location": {
                "latLng": {
                    "latitude": destination["lat"],
                    "longitude": destination["lng"]
                }
            }
        },
        "travelMode": "DRIVE",
        "routingPreference": "TRAFFIC_AWARE_OPTIMAL",
        "extraComputations": ["TRAFFIC_ON_POLYLINE"]
    }

    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": api_key,
        "X-Goog-FieldMask": (
            "routes.duration,"
            "routes.distanceMeters,"
            "routes.polyline.encodedPolyline,"
            "routes.travelAdvisory.speedReadingIntervals"
        )
    }

    response = requests.post(
        GOOGLE_ROUTES_URL,
        json=request_data,
        headers=headers,
        timeout=35
    )

    response.raise_for_status()
    data = response.json()

    if not data.get("routes"):
        raise ValueError("Google did not return traffic route information.")

    return data["routes"][0].get(
        "travelAdvisory", {}
    ).get("speedReadingIntervals", [])


def route_summary(route):
    """Read distance and duration from Google's route response."""

    duration_text = route.get("duration", "0s")
    duration = int(float(duration_text.rstrip("s")))

    length = route.get("distanceMeters", 0)

    # Google may not return a separate base duration.
    base_duration = duration

    return duration, length, base_duration


def decode_route(route):
    """Decode Google's route polyline for the map."""

    encoded = route.get("polyline", {}).get(
        "encodedPolyline"
    )

    if not encoded:
        return []

    try:
        return polyline.decode(encoded)
    except Exception:
        return []


def format_duration(seconds):
    minutes = max(1, round(seconds / 60))
    hours, mins = divmod(minutes, 60)
    return f"{hours} hr {mins} min" if hours else f"{mins} min"


def format_distance(metres):
    km = metres / 1000
    return f"{km:.1f} km"


def estimate_fares(distance_km):
    estimates = {}
    for name, values in FARE_SETTINGS.items():
        estimates[name] = max(
            values["minimum"],
            round(values["base"] + distance_km * values["per_km"], -1)
        )
    return estimates


def incident_description(item):
    details = item.get("incidentDetails", {})
    description = details.get("description", {})
    if isinstance(description, dict):
        description = description.get("value", "")
    if not description:
        description = item.get("description", "")
    typ = details.get("type", item.get("type", "Traffic incident"))
    return str(description or typ or "Traffic incident")


def incident_position(item):
    # HERE incident shape can contain multiple links and points.
    location = item.get("location", {})
    shape = location.get("shape", {})
    links = shape.get("links", [])
    for link in links:
        points = link.get("points", [])
        if points:
            point = points[0]
            if isinstance(point, dict) and "lat" in point and "lng" in point:
                return float(point["lat"]), float(point["lng"])
    return None


# ----------------------------- LOGIN WINDOW -----------------------------

class LoginWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title(f"{APP_NAME} | Sign in")
        self.geometry("480x590")
        self.minsize(420, 540)
        self.configure(fg_color=COLORS["background"])
        self.center_window()
        self.login_attempts = 0
        self.max_attempts = 5

        card = ctk.CTkFrame(self, fg_color=COLORS["panel"], corner_radius=22,
                            border_width=1, border_color=COLORS["border"])
        card.pack(fill="both", expand=True, padx=28, pady=28)

        ctk.CTkLabel(card, text="RouteFinder", font=ctk.CTkFont(size=30, weight="bold"),
                     text_color=COLORS["primary"]).pack(pady=(32, 2))
        ctk.CTkLabel(card, text="Jamaica", font=ctk.CTkFont(size=17, weight="bold"),
                     text_color=COLORS["text"]).pack()
        ctk.CTkLabel(card, text="Find a better way to get there.",
                     text_color=COLORS["muted"]).pack(pady=(5, 25))

        self.username = ctk.CTkEntry(card, placeholder_text="Username", height=45)
        self.username.pack(fill="x", padx=35, pady=8)
        self.password = ctk.CTkEntry(card, placeholder_text="Password", show="●", height=45)
        self.password.pack(fill="x", padx=35, pady=8)
        self.password.bind("<Return>", lambda _e: self.login())

        ctk.CTkButton(card, text="Sign in", height=44, corner_radius=10,
                      command=self.login).pack(fill="x", padx=35, pady=(18, 8))
        ctk.CTkButton(card, text="Forgot Password", height=35,
                      fg_color="transparent", hover_color=COLORS["Soft_blue"],
                      text_color=COLORS["Primary"], commanf=self.recover_account
                     ).pack(fill="x", padx=35, pady=5)
        ctk.CTkButton(card, text="Create a new account", height=42,
                      fg_color=COLORS["soft_blue"], hover_color="#DCEBFA",
                      text_color=COLORS["primary"], command=self.register).pack(
                          fill="x", padx=35, pady=7)
        ctk.CTkLabel(card, text="Your journey searches are saved to this computer.",
                     text_color=COLORS["muted"], font=ctk.CTkFont(size=11),
                     wraplength=330).pack(pady=(22, 15))

    def center_window(self):
        self.update_idletasks()
        x = (self.winfo_screenwidth() - 480) // 2
        y = (self.winfo_screenheight() - 590) // 2
        self.geometry(f"+{x}+{y}")

    def login(self):
        username = self.username.get().strip()
        password = self.password.get()
        if not username or not password:
            self.login_attempts += 1 
            messagebox.showerror("Invalid Username or Password",
                                 "Invalid Username or password. Both fields are required.")
                                 self.check_attempt_limit(username)
                                 return
            try:
                if verify_login(username, password):
                    self.login_attempts = 0
                    self.destroy()
                    app = RouteFinderApp(username)
            app.mainloop()
            return
            record_failed_attempt(username)
except (RuntimeError, sqlite3.Error) as 
exc:
    messagebox.showerror("Account Error", str(exc))
return

 self.login_attempts += 1
messagebox.showerror(
    "Invalid Username or Password",
    f"Invalid Username or Password.
    Attempt {self.login_attempts} of {self.max_attempts}."
)
self.password.delete(0, "end")
self.check_attempts_limit(username)

def check_attempt_limit(self, username):
    if self,login_attempts >=
    self.max_attempts:
    messagebox.showwarning(
        "Account recovery required",
        "You have used all five login attempts. Verify your registered four-digit PIN to create a new password."
    )
    self,recover_account()
    self.login_attempts + 0

    def recover_account(self):
        recovery = ctk,CTKToplevel(self)
        recovery.title("Recover account")
        recovery.geometry("380x360")
        recovery.transient(self)
        recovery.grab_set()

        ctk.CTKLabel(recovery, text="Account recovery",
                     font=ctk.CTkFont(size=22, weight="bold")).pack(pady=(22, 12))
        user_entry = ctk.CTkEntry(recovery, placeholder_text="Account username", width=280)
        user_entry.pack(pady=8)
        pin_entry = ctk.CTkEntry(recovery, placeholder_text="4-digit security PIN",
                                 show="â", width=280)
        pin_entry.pack(pady=8)
        new_password_entry = ctk.CTkEntry(recovery, placeholder_text="New password (8+ characters)",
                                          show="â", width=280)
        new_password_entry.pack(pady=8)
        confirm_entry = ctk.CTkEntry(recovery, placeholder_text="Confirm new password",
                                     show="â", width=280)
        confirm_entry.pack(pady=8)

        def submit_recovery():
    account_username = user_entry.get().strip()
    pin = pin_entry.get().strip()
    new_password = new_password_entry.get()
    confirmation = confirm_entry.get()

    # Validate empty fields
    if not account_username or not pin or not new_password or not confirmation:
        messagebox.showerror(
            "Missing Information",
            "Please complete all fields.",
            parent=recovery
        )
        return

    # Validate four-digit PIN
    if not pin.isdigit() or len(pin) != 4:
        messagebox.showerror(
            "Invalid PIN",
            "Your security PIN must contain exactly four digits.",
            parent=recovery
        )
        return

    # Check password length
    if len(new_password) < 8:
        messagebox.showerror(
            "Weak Password",
            "Your new password must contain at least 8 characters.",
            parent=recovery
        )
        return

    # Confirm new password
    if new_password != confirmation:
        messagebox.showerror(
            "Password Mismatch",
            "Your passwords do not match.",
            parent=recovery
        )
        return

    try:
        # Verify registered username and PIN
        if not verify_recovery_pin(account_username, pin):
            messagebox.showerror(
                "Verification Failed",
                "Incorrect username or four-digit PIN.",
                parent=recovery
            )
            return

        # Save the new password
        reset_password(account_username, new_password)

        messagebox.showinfo(
            "Password Successfully Reset",
            "Your new password has been saved successfully!\n\n"
            "You can now return to the login screen and sign in "
            "using your new password.",
            parent=recovery
        )

        # Automatically fill in the username
        self.username.delete(0, "end")
        self.username.insert(0, account_username)

        # Clear the old password field
        self.password.delete(0, "end")

        # Close recovery window
        recovery.destroy()

    except (ValueError, RuntimeError, sqlite3.Error) as exc:
        messagebox.showerror(
            "Recovery Error",
            str(exc),
            parent=recovery
        )

        ctk.CTkButton(recovery, text="Verify PIN and reset password",
                      command=submit_recovery, width=280).pack(pady=14)

    def register(self):
        username = self.username.get().strip()
        password = self.password.get()
        pin = ctk.CTkInputDialog(text="Create a 4-digit security PIN for account recovery:",
                                 title="Security PIN").get_input()
        if pin is None:
            return
        try:
            create_account(username, password, pin.strip())
            messagebox.showinfo("Account created",
                                "Your account was created. Your 4-digit PIN can be used to reset your password after five failed login attempts.")
            self.password.delete(0, "end")
        except (ValueError, RuntimeError, sqlite3.Error) as exc:
            messagebox.showerror("Could not create account", str(exc))
        
        else:
            messagebox.showerror("Sign in unsuccessful",
                                 "The username or password is incorrect.")

    def register(self):
        username = self.username.get().strip()
        password = self.password.get()
        pin = ctk.CTKInputDialog(text="Create a 4-digit security PIN for account recovery:",
                                 title="Security PIN").
        if pin is None: return
            
        try:
            create_account(username, password, pin.strip())
            messagebox.showinfo("Account created",
                                "Your account was created. Your 4-digit PIN can be used to reset your password after five failed login attempts."
                                 self.password.delete(0, "end")
        except ValueError, RuntimeError, sqlite3.Error) as exc:
            messagebox.showerror("Could not create account", str(exc))


# ----------------------------- MAIN APPLICATION -----------------------------

class RouteFinderApp(ctk.CTk):
    def __init__(self, username):
        super().__init__()
        self.username = username
        self.title(f"{APP_NAME} | Dashboard")
        self.geometry("1440x900")
        self.minsize(1120, 740)
        self.configure(fg_color=COLORS["background"])

        self.api_key_var = ctk.StringVar(value=os.getenv("GOOGLE_MAPS_API_KEY", ""))
        self.origin_var = ctk.StringVar()
        self.destination_var = ctk.StringVar()
        self.status_var = ctk.StringVar(value="Enter two locations to compare routes.")
        self.route_data = []
        self.incident_data = []
        self.origin_coords = None
        self.destination_coords = None
        self.route_lines = []

        self.build_layout()

    def build_layout(self):
        header = ctk.CTkFrame(self, fg_color=COLORS["panel"], corner_radius=0,
                              border_width=0)
        header.pack(fill="x")
        ctk.CTkLabel(header, text="RouteFinder Jamaica",
                     font=ctk.CTkFont(size=23, weight="bold"),
                     text_color=COLORS["primary"]).pack(side="left", padx=24, pady=17)
        ctk.CTkLabel(header, text=f"Signed in as {self.username}",
                     text_color=COLORS["muted"]).pack(side="right", padx=24)
        ctk.CTkButton(header, text="Sign out", width=95, height=32,
                      fg_color="#EDF2F7", hover_color="#E1E8F0",
                      text_color=COLORS["text"], command=self.sign_out).pack(
                          side="right", padx=8)

        self.tabs = ctk.CTkTabview(self, fg_color=COLORS["background"],
                                   segmented_button_selected_color=COLORS["primary"],
                                   segmented_button_selected_hover_color=COLORS["primary_hover"])
        self.tabs.pack(fill="both", expand=True, padx=18, pady=(10, 6))
        self.tabs.add("Plan a journey")
        self.tabs.add("Journey history")
        self.tabs.add("Fare information")

        self.build_planner_tab()
        self.build_history_tab()
        self.build_fare_tab()

        footer = ctk.CTkLabel(self,
            text="Traffic and route results depend on API coverage and availability. Fare amounts are estimates.",
            text_color=COLORS["muted"], font=ctk.CTkFont(size=11))
        footer.pack(pady=(0, 8))

    def build_planner_tab(self):
        tab = self.tabs.tab("Plan a journey")
        tab.grid_columnconfigure(0, weight=0, minsize=365)
        tab.grid_columnconfigure(1, weight=1)
        tab.grid_rowconfigure(1, weight=1)

        search_card = ctk.CTkFrame(tab, fg_color=COLORS["panel"], corner_radius=16,
                                   border_width=1, border_color=COLORS["border"])
        search_card.grid(row=0, column=0, sticky="ew", padx=(0, 10), pady=(5, 10))
        ctk.CTkLabel(search_card, text="Where are you going?",
                     font=ctk.CTkFont(size=19, weight="bold"),
                     text_color=COLORS["text"]).pack(anchor="w", padx=18, pady=(15, 8))
        self.origin_entry = ctk.CTkEntry(search_card, textvariable=self.origin_var,
            placeholder_text="Starting location (e.g. Half-Way-Tree)", height=42)
        self.origin_entry.pack(fill="x", padx=18, pady=6)
        self.destination_entry = ctk.CTkEntry(search_card, textvariable=self.destination_var,
            placeholder_text="Destination (e.g. Spanish Town)", height=42)
        self.destination_entry.pack(fill="x", padx=18, pady=6)
        self.destination_entry.bind("<Return>", lambda _e: self.search_routes())

        ctk.CTkLabel(search_card, text="Google Maps API key",
                     text_color=COLORS["muted"], font=ctk.CTkFont(size=12)).pack(
                         anchor="w", padx=18, pady=(8, 3))
        self.api_entry = ctk.CTkEntry(search_card, textvariable=self.api_key_var,
                                      placeholder_text="Paste your Google Maps API key", show="•",
                                      height=38)
        self.api_entry.pack(fill="x", padx=18, pady=(0, 8))
        ctk.CTkButton(search_card, text="Find routes and check traffic",
                      height=44, command=self.search_routes).pack(
                          fill="x", padx=18, pady=(5, 10))
        ctk.CTkLabel(search_card, textvariable=self.status_var, wraplength=315,
                     justify="left", text_color=COLORS["muted"]).pack(
                         anchor="w", padx=18, pady=(0, 15))

        results_card = ctk.CTkFrame(tab, fg_color=COLORS["panel"], corner_radius=16,
                                    border_width=1, border_color=COLORS["border"])
        results_card.grid(row=1, column=0, sticky="nsew", padx=(0, 10), pady=(0, 5))
        ctk.CTkLabel(results_card, text="Route comparisons",
                     font=ctk.CTkFont(size=18, weight="bold"),
                     text_color=COLORS["text"]).pack(anchor="w", padx=15, pady=(13, 6))
        self.results_scroll = ctk.CTkScrollableFrame(results_card, fg_color="transparent")
        self.results_scroll.pack(fill="both", expand=True, padx=8, pady=5)
        self.clear_results_message()

        right = ctk.CTkFrame(tab, fg_color=COLORS["panel"], corner_radius=16,
                             border_width=1, border_color=COLORS["border"])
        right.grid(row=0, column=1, rowspan=2, sticky="nsew", padx=(0, 0), pady=5)
        right.grid_rowconfigure(0, weight=3)
        right.grid_rowconfigure(1, weight=2)
        right.grid_columnconfigure(0, weight=1)

        map_header = ctk.CTkFrame(right, fg_color="transparent")
        map_header.grid(row=0, column=0, sticky="new", padx=12, pady=(10, 5))
        ctk.CTkLabel(map_header, text="Route map",
                     font=ctk.CTkFont(size=18, weight="bold"),
                     text_color=COLORS["text"]).pack(side="left")
        ctk.CTkLabel(map_header, text="Green = route | Red = reported incident",
                     text_color=COLORS["muted"], font=ctk.CTkFont(size=11)).pack(
                         side="right")

        self.map_widget = tkintermapview.TkinterMapView(right, corner_radius=12)
        self.map_widget.grid(row=0, column=0, sticky="nsew", padx=12, pady=(42, 10))
        self.map_widget.set_position(17.9714, -76.7931)
        self.map_widget.set_zoom(11)

        incident_frame = ctk.CTkFrame(right, fg_color="#F8FAFD", corner_radius=12)
        incident_frame.grid(row=1, column=0, sticky="nsew", padx=12, pady=(0, 12))
        ctk.CTkLabel(incident_frame, text="Traffic alerts and road blockages",
                     font=ctk.CTkFont(size=16, weight="bold"),
                     text_color=COLORS["text"]).pack(anchor="w", padx=12, pady=(10, 4))
        self.incident_text = ctk.CTkTextbox(incident_frame, height=130,
                                            fg_color="#FFFFFF", text_color=COLORS["text"],
                                            border_color=COLORS["border"], border_width=1)
        self.incident_text.pack(fill="both", expand=True, padx=10, pady=(2, 10))
        self.incident_text.insert("end", "Traffic alerts will appear here after a search.")
        self.incident_text.configure(state="disabled")

    def clear_results_message(self):
        for child in self.results_scroll.winfo_children():
            child.destroy()
        ctk.CTkLabel(self.results_scroll,
            text="Your route options will appear here.\n\nEnter a starting point and destination to begin.",
            text_color=COLORS["muted"], justify="center").pack(pady=35)

    def build_history_tab(self):
        tab = self.tabs.tab("Journey history")
        ctk.CTkLabel(tab, text="Your recent searches",
                     font=ctk.CTkFont(size=21, weight="bold"),
                     text_color=COLORS["text"]).pack(anchor="w", padx=18, pady=18)
        self.history_frame = ctk.CTkScrollableFrame(tab, fg_color=COLORS["panel"])
        self.history_frame.pack(fill="both", expand=True, padx=18, pady=(0, 15))
        self.refresh_history()

    def refresh_history(self):
        if not hasattr(self, "history_frame"):
            return
        for child in self.history_frame.winfo_children():
            child.destroy()
        rows = get_history(self.username)
        if not rows:
            ctk.CTkLabel(self.history_frame, text="No journeys saved yet.",
                         text_color=COLORS["muted"]).pack(pady=30)
            return
        for origin, destination, searched_at in rows:
            row = ctk.CTkFrame(self.history_frame, fg_color="#F7F9FC", corner_radius=10)
            row.pack(fill="x", padx=10, pady=6)
            ctk.CTkLabel(row, text=f"{origin}  →  {destination}",
                         font=ctk.CTkFont(weight="bold"),
                         text_color=COLORS["text"]).pack(anchor="w", padx=12, pady=(9, 2))
            ctk.CTkLabel(row, text=searched_at, text_color=COLORS["muted"]).pack(
                anchor="w", padx=12, pady=(0, 9))

    def build_fare_tab(self):
        tab = self.tabs.tab("Fare information")
        ctk.CTkLabel(tab, text="Estimated transportation fares",
                     font=ctk.CTkFont(size=21, weight="bold"),
                     text_color=COLORS["text"]).pack(anchor="w", padx=18, pady=(18, 5))
        ctk.CTkLabel(tab,
            text="These are sample estimates only. They are calculated from route distance using editable settings in the Python file. Confirm actual fares with the transport operator.",
            text_color=COLORS["muted"], wraplength=900, justify="left").pack(
                anchor="w", padx=18, pady=(0, 15))
        for name, settings in FARE_SETTINGS.items():
            card = ctk.CTkFrame(tab, fg_color=COLORS["panel"], corner_radius=12)
            card.pack(fill="x", padx=18, pady=7)
            ctk.CTkLabel(card, text=name, font=ctk.CTkFont(size=16, weight="bold"),
                         text_color=COLORS["text"]).pack(anchor="w", padx=16, pady=(12, 3))
            ctk.CTkLabel(card,
                text=f"Base: J${settings['base']}   +   J${settings['per_km']} per km   |   Minimum: J${settings['minimum']}",
                text_color=COLORS["muted"]).pack(anchor="w", padx=16, pady=(0, 12))

    def search_routes(self):
        origin_text = self.origin_var.get().strip()
        destination_text = self.destination_var.get().strip()
        api_key = self.api_key_var.get().strip()
        if not origin_text or not destination_text:
            messagebox.showwarning("Missing locations", "Enter both a starting location and destination.")
            return
        if not api_key:
            messagebox.showwarning("API key required",
                "Enter your Google maps API key. You can create one at platform.here.com.")
            return

        self.status_var.set("Searching locations, calculating routes and checking traffic…")
        self.clear_results_message()
        self.set_incident_text("Checking for traffic incidents…")
        threading.Thread(
            target=self.route_worker,
            args=(origin_text, destination_text, api_key),
            daemon=True
        ).start()

    def route_worker(self, origin_text, destination_text,
                 api_key, transport_mode):

    try:
        origin = google_geocode(origin_text, api_key)
        destination = google_geocode(destination_text, api_key)

        # Google does not have a separate TAXI or COASTER
        # travel mode. These use road-route approximations.
        if transport_mode == "JUTC Bus":
            google_mode = "TRANSIT"
        else:
            google_mode = "DRIVE"

        fast_routes = get_route(
            origin,
            destination,
            api_key,
            travel_mode=google_mode,
            alternatives=False
        )

        short_routes = []

        # Traffic information is available for driving routes.
        if google_mode == "DRIVE":
            try:
                incidents = get_traffic_info(
                    origin, destination, api_key
                )
                incident_status = "ok"
                incident_error = ""

            except Exception as exc:
                incidents = []
                incident_status = "unavailable"
                incident_error = str(exc)
        else:
            incidents = []
            incident_status = "unavailable"
            incident_error = (
                "Google driving traffic information is not "
                "being used to confirm public transport conditions."
            )

        self.after(0, lambda: self.show_results(
            origin_text,
            destination_text,
            origin,
            destination,
            fast_routes,
            short_routes,
            incidents,
            incident_status,
            incident_error,
            transport_mode
        ))

    except Exception as exc:
        self.after(0, lambda: self.show_error(str(exc)))

    def show_error(self, error):
        self.status_var.set("Could not complete the route search.")
        messagebox.showerror("Route search error",
            f"{error}\n\nCheck your internet connection, Google Maps API key, account access and API quota.")

    def show_results(self, origin_text, destination_text, origin, destination,
                     fast_routes, short_routes, incidents, incident_status, incident_error):
        self.origin_coords = origin
        self.destination_coords = destination
        self.route_data = []
        self.incident_data = incidents

        combined = []
        for index, route in enumerate(fast_routes):
            combined.append((f"Fast route {index + 1}", route, "fast"))
        # Add the shortest route only if it is not essentially identical to a fast route.
        if short_routes:
            short_route = short_routes[0]
            short_duration, short_length, _ = route_summary(short_route)
            if not any(abs(route_summary(r)[1] - short_length) < 100 for _, r, _ in combined):
                combined.append(("Shortest-distance route", short_route, "short"))

        for label, route, mode in combined:
            duration, length, base_duration = route_summary(route)
            self.route_data.append({
                "label": label, "route": route, "mode": mode,
                "duration": duration, "length": length,
                "base_duration": base_duration,
                "points": decode_route(route)
            })

        self.draw_routes(origin, destination)
        self.display_route_cards()
        self.display_incidents(incidents, incident_status, incident_error)
        save_journey(self.username, origin_text, destination_text)
        self.refresh_history()

        if incident_status == "ok":
            self.status_var.set(
                f"Found {len(self.route_data)} route option(s). "
                f"Google Maps returned {len(incidents)} traffic speed incident(s)."
            )
        else:
            self.status_var.set(
                "Routes found, but live incident information could not be confirmed."
            )

    def display_route_cards(self):
        for child in self.results_scroll.winfo_children():
            child.destroy()
        if not self.route_data:
            ctk.CTkLabel(self.results_scroll, text="No route options were returned.",
                         text_color=COLORS["muted"]).pack(pady=20)
            return

        fastest_time = min(r["duration"] for r in self.route_data)
        shortest_distance = min(r["length"] for r in self.route_data)

        for index, data in enumerate(self.route_data):
            distance_km = data["length"] / 1000
            fares = estimate_fares(distance_km)
            if data["duration"] == fastest_time:
                tag, tag_color = "FASTEST", COLORS["soft_green"]
            elif data["length"] == shortest_distance:
                tag, tag_color = "SHORTEST DISTANCE", COLORS["soft_blue"]
            else:
                tag, tag_color = "ALTERNATIVE", "#F1F4F8"

            card = ctk.CTkFrame(self.results_scroll, fg_color="#FFFFFF",
                                corner_radius=12, border_width=1,
                                border_color=COLORS["border"])
            card.pack(fill="x", padx=4, pady=7)
            top = ctk.CTkFrame(card, fg_color="transparent")
            top.pack(fill="x", padx=12, pady=(10, 3))
            ctk.CTkLabel(top, text=data["label"],
                         font=ctk.CTkFont(size=15, weight="bold"),
                         text_color=COLORS["text"]).pack(side="left")
            ctk.CTkLabel(top, text=tag, fg_color=tag_color,
                         text_color=COLORS["text"], corner_radius=7,
                         padx=8, pady=3).pack(side="right")
            ctk.CTkLabel(card,
                text=f"Estimated driving time: {format_duration(data['duration'])}",
                text_color=COLORS["text"]).pack(anchor="w", padx=12, pady=2)
            ctk.CTkLabel(card,
                text=f"Distance: {format_distance(data['length'])}",
                text_color=COLORS["muted"]).pack(anchor="w", padx=12, pady=2)

            fare_text = "   •   ".join(f"{name.split(' (')[0]}: J${amount:,}"
                                      for name, amount in fares.items())
            ctk.CTkLabel(card, text=fare_text, text_color=COLORS["primary"],
                         wraplength=305, justify="left").pack(anchor="w", padx=12, pady=5)
            ctk.CTkButton(card, text="Show this route on map", height=31,
                          command=lambda i=index: self.focus_route(i)).pack(
                              fill="x", padx=12, pady=(3, 10))

    def draw_routes(self, origin, destination):
        self.map_widget.delete_all_marker()
        self.map_widget.delete_all_path()
        self.route_lines = []
        # Draw alternatives with distinct colours.
        line_colors = ["#25845B", "#3978C5", "#D18A27", "#8257B5"]
        for i, data in enumerate(self.route_data):
            points = data["points"]
            if len(points) >= 2:
                path = self.map_widget.set_path(points, color=line_colors[i % len(line_colors)],
                                                width=5)
                self.route_lines.append(path)

        self.map_widget.set_marker(origin["lat"], origin["lng"], text="START")
        self.map_widget.set_marker(destination["lat"], destination["lng"], text="DESTINATION")
        self.map_widget.set_position(
            (origin["lat"] + destination["lat"]) / 2,
            (origin["lng"] + destination["lng"]) / 2
        )
        self.map_widget.set_zoom(10)

    def focus_route(self, index):
        if index < len(self.route_data):
            points = self.route_data[index]["points"]
            if points:
                self.map_widget.set_path(points, color="#25845B", width=7)
                self.map_widget.set_position(points[len(points)//2][0],
                                             points[len(points)//2][1])
                self.map_widget.set_zoom(12)

    def set_incident_text(self, text):
        self.incident_text.configure(state="normal")
        self.incident_text.delete("1.0", "end")
        self.incident_text.insert("end", text)
        self.incident_text.configure(state="disabled")

    def display_incidents(self, traffic_data, status, error):

    if status != "ok":
        self.set_incident_text(
            "LIVE TRAFFIC INFORMATION: UNAVAILABLE\n\n"
            "Google Maps did not return usable traffic information.\n\n"
            "This does NOT mean that roads are clear.\n\n"
            f"Details: {error[:500]}"
        )
        return

    if not traffic_data:
        self.set_incident_text(
            "TRAFFIC INFORMATION: NO SPEED DATA RETURNED\n\n"
            "Google did not return traffic speed intervals "
            "for this route.\n\n"
            "Roads are NOT confirmed clear."
        )
        return

    lines = ["GOOGLE MAPS LIVE TRAFFIC INFORMATION:\n"]

    for index, item in enumerate(traffic_data, start=1):

        speed = item.get("speed", "UNKNOWN")

        if speed == "NORMAL":
            description = "Normal traffic flow"

        elif speed == "SLOW":
            description = "Slow traffic"

        elif speed == "TRAFFIC_JAM":
            description = "Heavy traffic congestion"

        else:
            description = "Traffic conditions unknown"

        lines.append(
            f"{index}. {description}"
        )

    self.set_incident_text("\n\n".join(lines))

    def sign_out(self):
        self.destroy()
        login = LoginWindow()
        login.mainloop()


if __name__ == "__main__":
    initialize_database()
    login = LoginWindow()
    login.mainloop()
