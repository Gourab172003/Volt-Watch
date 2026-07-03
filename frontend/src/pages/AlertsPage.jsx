import React, { useEffect, useState } from "react";
import { api, withAuth } from "../api/client";
import { useAuth } from "../context/AuthContext";
import DataTable from "../components/DataTable";

export default function AlertsPage() {
  const { token } = useAuth();
  const [rows, setRows] = useState([]);

  useEffect(() => {
    api.get("/alerts", withAuth(token)).then((res) => setRows(res.data));
  }, [token]);

  const columns = [
    { key: "vehicle_id", label: "Vehicle ID" },
    { key: "severity", label: "Severity" },
    { key: "title", label: "Title" },
    { key: "message", label: "Message" },
    { key: "status", label: "Status" },
    { key: "created_at", label: "Created At" }
  ];

  return (
    <div>
      <h2>Alerts</h2>
      <DataTable columns={columns} rows={rows} />
    </div>
  );
}