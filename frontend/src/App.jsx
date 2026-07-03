import React from "react";
import { Navigate, Route, Routes } from "react-router-dom";
import { useAuth } from "./context/AuthContext";
import Layout from "./components/Layout";
import LoginPage from "./pages/LoginPage";
import DashboardPage from "./pages/DashboardPage";
import VehiclesPage from "./pages/VehiclesPage";
import AlertsPage from "./pages/AlertsPage";
import MaintenancePage from "./pages/MaintenancePage";

function Protected({ children }) {
  const { isAuthenticated } = useAuth();
  return isAuthenticated ? children : <Navigate to="/login" />;
}

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route path="/" element={<Navigate to="/dashboard" />} />
      <Route path="/dashboard" element={<Protected><Layout><DashboardPage /></Layout></Protected>} />
      <Route path="/vehicles" element={<Protected><Layout><VehiclesPage /></Layout></Protected>} />
      <Route path="/alerts" element={<Protected><Layout><AlertsPage /></Layout></Protected>} />
      <Route path="/maintenance" element={<Protected><Layout><MaintenancePage /></Layout></Protected>} />
    </Routes>
  );
}