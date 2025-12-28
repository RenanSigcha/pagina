import "./globals.css";

import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Credito Nova",
  description: "Plataforma moderna de crédito, cobranza e inventario"
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="es">
      <body>{children}</body>
    </html>
  );
}
