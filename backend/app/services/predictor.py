def predict_failure_risk_24h(health_score: float, battery_temp_c: float, motor_temp_c: float) -> float:
    risk = (100 - health_score) * 0.7
    if battery_temp_c > 48: risk += 15
    if motor_temp_c > 75: risk += 15
    return max(0.0, min(100.0, risk))