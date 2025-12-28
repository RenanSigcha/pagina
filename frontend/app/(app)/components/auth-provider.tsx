"use client";

import { createContext, useContext, useEffect, useMemo, useState } from "react";

import type { Role } from "@/lib/roles";

interface AuthState {
  token: string | null;
  role: Role | null;
}

interface AuthContextValue extends AuthState {
  login: (token: string, role: Role) => void;
  logout: () => void;
}

const AuthContext = createContext<AuthContextValue | undefined>(undefined);

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [token, setToken] = useState<string | null>(null);
  const [role, setRole] = useState<Role | null>(null);

  useEffect(() => {
    const storedToken = localStorage.getItem("jwt");
    const storedRole = localStorage.getItem("role") as Role | null;
    if (storedToken) {
      setToken(storedToken);
    }
    if (storedRole) {
      setRole(storedRole);
    }
  }, []);

  const value = useMemo<AuthContextValue>(
    () => ({
      token,
      role,
      login: (nextToken, nextRole) => {
        localStorage.setItem("jwt", nextToken);
        localStorage.setItem("role", nextRole);
        setToken(nextToken);
        setRole(nextRole);
      },
      logout: () => {
        localStorage.removeItem("jwt");
        localStorage.removeItem("role");
        setToken(null);
        setRole(null);
      }
    }),
    [token, role]
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error("useAuth must be used within AuthProvider");
  }
  return context;
}
