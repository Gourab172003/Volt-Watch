import React, { createContext, useContext, useMemo, useState } from "react";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [token, setToken] = useState(localStorage.getItem("vw_token"));
  const [user, setUser] = useState(JSON.parse(localStorage.getItem("vw_user") || "null"));

  const login = (newToken, newUser) => {
    setToken(newToken);
    setUser(newUser);
    localStorage.setItem("vw_token", newToken);
    localStorage.setItem("vw_user", JSON.stringify(newUser));
  };

  const logout = () => {
    setToken(null);
    setUser(null);
    localStorage.removeItem("vw_token");
    localStorage.removeItem("vw_user");
  };

  const value = useMemo(() => ({ token, user, login, logout, isAuthenticated: !!token }), [token, user]);
  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  return useContext(AuthContext);
}