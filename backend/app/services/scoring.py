def compute_health_score(battery_temp_c: float, motor_temp_c: float, voltage_v: float, current_a: float) -> float:
    score = 100.0
    if battery_temp_c > 45: score -= (battery_temp_c - 45) * 1.2
    if motor_temp_c > 70: score -= (motor_temp_c - 70) * 1.0
    if voltage_v < 42: score -= (42 - voltage_v) * 2
    if current_a > 35: score -= (current_a - 35) * 0.8
    return max(0.0, min(100.0, score))