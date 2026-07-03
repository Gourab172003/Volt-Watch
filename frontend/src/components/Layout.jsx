import React from "react";
import { Link, useLocation } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function Layout({ children }) {
  const { pathname } = useLocation();
  const { user, logout } = useAuth();

  const nav = [
    ["/dashboard", "Dashboard"],
    ["/vehicles", "Vehicles"],
    ["/alerts", "Alerts"],
    ["/maintenance", "Maintenance"]
  ];

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <h2>Volt-Watch</h2>
        {nav.map(([path, label]) => (
          <Link key={path} className={pathname === path ? "active" : ""} to={path}>{label}</Link>
        ))}
        <button className="logout-btn" onClick={logout}>Logout</button>
      </aside>
      <main className="main">
        <header className="topbar">
          <div>
            <h1>{user?.role?.toUpperCase()} PANEL</h1>
            <p>{user?.name} ({user?.email})</p>
          </div>
        </header>
        {children}
      </main>
    </div>
  );
}