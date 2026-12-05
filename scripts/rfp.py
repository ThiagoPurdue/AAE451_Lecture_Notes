"""The givens of the course request for proposal (RFP), typed here and nowhere else.

Source: the AAE 451 RFP, "Fixed-Wing Aircraft Design, Build and Flight Test" (on Brightspace).
A page or a figure that prints one of these values takes it from this file through the
chapter's record(), so that scripts/check_values.py finds it on the page. When the RFP
changes, change the value here, rerun the figures, and correct the pages the check names.

Only what the RFP states is here. Nothing a team derives from it belongs in this file.
"""

RFP = {
    # geometry and weight
    "storage_width_cm": 75,          # storage volume, width
    "storage_height_cm": 75,         # storage volume, height
    "storage_length_cm": 150,        # storage volume, length
    "span_max_cm": 150,              # wingspan, up to
    "mtow_max_kg": 6,                # maximum takeoff weight, as a mass
    "mtow_max_N": 58.84,             # maximum takeoff weight, as the RFP states it
    # mission
    "takeoff_max_m": 25,             # all ground contact points off the ground within
    "climb_altitude_m": 30,          # altitude to climb to after takeoff
    "laps": 3,                       # full laps of the course
    "grass_max_cm": 10,              # soft field: grass up to
    # propulsion
    "power_max_W": 1000,             # electrical power of the complete propulsion system
    # flight test attributes
    "assembly_max_min": 5,           # storage to flight configuration, less than
    "loading_max_min": 2,            # payload and battery installed and secured, less than
    # payload
    "payload_cubes_min": 1,          # minimum number of payload cubes
    "cube_side_mm": 50.8,            # length of a cube in each direction
    "cube_side_tol_mm": 1,
    "cube_mass_g": 520,
    "cube_mass_tol_g": 10,
    # budget
    "budget_usd": 400,
    # provided equipment: the control, avionic and sensor components each team receives
    "provided": ("2.4 GHz transmitter", "2.4 GHz receiver", "Pixhawk 6C flight controller and included cables",
                 "Power module for Pixhawk", "GPS antenna", "Digital airspeed sensor"),
}
