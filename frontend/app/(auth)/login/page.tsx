"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";

import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { roleLabels, type Role } from "@/lib/roles";
import { AuthProvider, useAuth } from "@/app/(app)/components/auth-provider";

function LoginForm() {
  const router = useRouter();
  const { login } = useAuth();
  const [role, setRole] = useState<Role>("admin");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const handleSubmit = (event: React.FormEvent) => {
    event.preventDefault();
    login("demo-token", role);
    router.push("/dashboard");
  };

  return (
    <div className="min-h-screen flex items-center justify-center px-6">
      <form
        onSubmit={handleSubmit}
        className="glass w-full max-w-md rounded-3xl p-8 shadow-glow"
      >
        <div className="mb-6">
          <p className="text-sm uppercase tracking-[0.3em] text-muted">Credito Nova</p>
          <h1 className="text-3xl font-semibold mt-2">Bienvenido</h1>
          <p className="text-muted mt-2">
            Ingresa con tu cuenta y selecciona el rol para simular permisos.
          </p>
        </div>
        <div className="space-y-4">
          <Input
            type="email"
            placeholder="Correo"
            value={email}
            onChange={(event) => setEmail(event.target.value)}
            required
          />
          <Input
            type="password"
            placeholder="Contraseña"
            value={password}
            onChange={(event) => setPassword(event.target.value)}
            required
          />
          <select
            className="w-full rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-sm text-white"
            value={role}
            onChange={(event) => setRole(event.target.value as Role)}
          >
            {Object.entries(roleLabels).map(([key, label]) => (
              <option key={key} value={key} className="text-slate-900">
                {label}
              </option>
            ))}
          </select>
        </div>
        <Button className="mt-6 w-full" type="submit">
          Ingresar
        </Button>
      </form>
    </div>
  );
}

export default function LoginPage() {
  return (
    <AuthProvider>
      <LoginForm />
    </AuthProvider>
  );
}
