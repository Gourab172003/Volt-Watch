import React, { useEffect, useState } from "react";
import { api, withAuth } from "../api/client";
import { useAuth } from "../context/AuthContext";

export default function VehiclesPage() {
  const { token } = useAuth();
  const [rows, setRows] = useState([]);
  const [selected, setSelected] = useState(null);
  const [history, setHistory] = useState([]);

  useEffect(() => {
    api.get("/vehicles", withAuth(token)).then((res) => setRows(res.data));
  }, [token]);

  const loadHistory = async (vehicleId) => {
    setSelected(vehicleId);
    const { data } = await api.get(`/telemetry/vehicle/${vehicleId}`, withAuth(token));
    setHistory(data);
  };

  return (
    <div>
      <h2>Fleet Vehicles</h2>
      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>VIN</th><th>Model</th><th>Fleet</th><th>Battery(kWh)</th><th>Odometer</th><th>Status</th><th>Action</th>
            </tr>
          </thead>
          <tbody>
            {rows.map((r) => (
              <tr key={r.id}>
                <td>{r.vin}</td>
                <td>{r.model_name}</td>
                <td>{r.fleet_name}</td>
                <td>{r.battery_capacity_kwh}</td>
                <td>{r.odometer_km}</td>
                <td>{r.status}</td>
                <td><button onClick={() => loadHistory(r.id)}>View Telemetry</button></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {selected && (
        <div className="panel" style={{ marginTop: 12 }}>
          <h3>Recent Telemetry (Vehicle ID: {selected})</h3>
          <div className="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Time</th><th>SOC</th><th>Bat Temp</th><th>Motor Temp</th><th>Voltage</th><th>Current</th><th>Health</th><th>Risk 24h</th>
                </tr>
              </thead>
              <tbody>
                {history.map((h) => (
                  <tr key={h.id}>
                    <td>{h.timestamp}</td>
                    <td>{h.battery_soc}</td>
                    <td>{h.battery_temp_c}</td>
                    <td>{h.motor_temp_c}</td>
                    <td>{h.voltage_v}</td>
                    <td>{h.current_a}</td>
                    <td>{h.health_score}</td>
                    <td>{h.failure_risk_24h}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  );
}