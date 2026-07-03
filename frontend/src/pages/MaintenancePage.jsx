import React, { useEffect, useState } from "react";
import { api, withAuth } from "../api/client";
import { useAuth } from "../context/AuthContext";
import DataTable from "../components/DataTable";

export default function MaintenancePage() {
  const { token } = useAuth();
  const [rows, setRows] = useState([]);

  useEffect(() => {
    api.get("/maintenance", withAuth(token)).then((res) => setRows(res.data));
  }, [token]);

  const columns = [
    { key: "vehicle_id", label: "Vehicle ID" },
    { key: "recommendation", label: "Recommendation" },
    { key: "priority", label: "Priority" },
    { key: "created_at", label: "Created At" }
  ];

  return (
    <div>
      <h2>Maintenance Recommendations</h2>
      <DataTable columns={columns} rows={rows} />
    </div>
  );
}