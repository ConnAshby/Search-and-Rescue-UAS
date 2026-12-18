import time
from pymavlink import mavutil

# Hardware & Flight Configuration (Use 'tcp:127.0.0.1:5762' for SITL testing)
CONNECTION_STR = '/dev/serial0'
BAUD_RATE = 921600
CONFIRM_ALT_M = 25.0
LOITER_RADIUS_M = 40.0

# Two-Stage AI Confidence Thresholds
CANDIDATE_CONF_THRESH = 0.45   # Stage 1 (40m search): Trigger descent at >= 45% confidence
CONFIRMED_CONF_THRESH = 0.70   # Stage 2 (25m orbit): Confirm target at >= 70% confidence
CANDIDATE_FRAMES_REQ = 2       # Require 2 consecutive frames before diving to 25m

def get_fresh_position(master):
    """Drain queued telemetry packets and return the latest real-time GPS fix."""
    while master.recv_match(blocking=False) is not None:
        pass
    return master.recv_match(type='GLOBAL_POSITION_INT', blocking=True, timeout=5)

def trigger_target_confirmation(master):
    """Capture current GPS coordinates and command a 25m GUIDED orbit over the target."""
    pos = get_fresh_position(master)
    if not pos:
        print("[ERROR] No GPS fix available for target lock.")
        return

    target_lat = pos.lat
    target_lon = pos.lon

    # Switch ArduPlane to GUIDED mode (Mode 15) to command exact orbit coordinates & altitude
    master.mav.set_mode_send(
        master.target_system,
        mavutil.mavlink.MAV_MODE_FLAG_CUSTOM_MODE_ENABLED,
        15
    )
    time.sleep(0.3)

    # Command unlimited orbit at 25m AGL over the detected target
    master.mav.mission_item_int_send(
        master.target_system,
        master.target_component,
        0,
        mavutil.mavlink.MAV_FRAME_GLOBAL_RELATIVE_ALT_INT,
        mavutil.mavlink.MAV_CMD_NAV_LOITER_UNLIM,
        2,
        1,
        0, 0, LOITER_RADIUS_M, 0,
        target_lat,
        target_lon,
        CONFIRM_ALT_M
    )

    master.mav.statustext_send(
        mavutil.mavlink.MAV_SEVERITY_CRITICAL,
        b"SAR CANDIDATE: Descending to 25m LOITER to confirm target!"
    )
    print(f"[LOCKED] Orbiting ({target_lat/1e7:.6f}, {target_lon/1e7:.6f}) at {CONFIRM_ALT_M}m AGL.")

def main():
    print(f"Connecting to ArduPlane on {CONNECTION_STR}...")
    master = mavutil.mavlink_connection(CONNECTION_STR, baud=BAUD_RATE)
    master.wait_heartbeat()
    print(f"Heartbeat locked (System {master.target_system}). Monitoring passively...")

    # Configure tight 40m loiter radius for ATOMRC Dolphin
    master.mav.param_set_send(
        master.target_system, master.target_component,
        b'WP_LOITER_RAD', LOITER_RADIUS_M, mavutil.mavlink.MAV_PARAM_TYPE_REAL32
    )

    # Passive search loop — does NOT interfere with pilot takeoff or AUTO search grid
    while True:
        # TODO: Replace simulated trigger with live Hailo-8L SAHI detection loop
        user_cmd = input("\n[PASSIVE SEARCH] Press ENTER when AI detects candidate (or 'q' to quit): ")
        if user_cmd.strip().lower() == 'q':
            break
        trigger_target_confirmation(master)

if __name__ == "__main__":
    main()
