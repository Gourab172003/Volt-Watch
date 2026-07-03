import React, { useEffect, useState } from "react";
import { api, withAuth } from "../api/client";
import { useAuth } from "../context/AuthContext";
import StatCard from "../components/StatCard";

export default function DashboardPage() {
  const { token } = useAuth();
  const [summary, setSummary] = useState(null);

  useEffect(() => {
    api.get("/dashboard/summary", withAuth(token)).then((res) => setSummary(res.data));
  }, [token]);

  if (!summary) return <div>Loading dashboard...</div>;

  return (
    <div>
      <div className="grid-4">
        <StatCard title="Total Vehicles" value={summary.total_vehicles} subtitle="Active fleet units" />
        <StatCard title="Open Alerts" value={summary.open_alerts} subtitle="Require attention" />
        <StatCard title="Avg Health Score" value={`${summary.avg_health_score}%`} subtitle="Fleet battery + motor health" />
        <StatCard title="Avg Failure Risk (24h)" value={`${summary.avg_failure_risk_24h}%`} subtitle="Predicted failure probability" />
      </div>

      <div className="panel">
        <h3>Operational Summary</h3>
        <p>Volt-Watch predicts failure patterns and enables preventive EV maintenance planning.</p>
        <a href="http://localhost:8000/reports/summary.txt" target="_blank" rel="noreferrer">
          Download Fleet Summary Report
        </a>
      </div>
    </div>
  );
}