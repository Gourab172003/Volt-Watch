def detect_anomaly(battery_temp_c: float, motor_temp_c: float, voltage_v: float, current_a: float) -> tuple[bool, str]:
    if battery_temp_c > 50:
        return True, "Battery overheating anomaly detected"
    if motor_temp_c > 85:
        return True, "Motor overheating anomaly detected"
    if voltage_v < 40:
        return True, "Battery voltage drop anomaly detected"
    if current_a > 45:
        return True, "Abnormal current draw detected"
    return False, ""