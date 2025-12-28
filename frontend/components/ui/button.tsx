import type React from "react";

import { clsx } from "clsx";

interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: "primary" | "secondary" | "ghost";
}

export function Button({ className, variant = "primary", ...props }: ButtonProps) {
  return (
    <button
      className={clsx(
        "inline-flex items-center justify-center rounded-full px-5 py-2 text-sm font-semibold transition",
        variant === "primary" && "bg-nebula text-white shadow-glow hover:opacity-90",
        variant === "secondary" && "bg-white/10 text-white hover:bg-white/20",
        variant === "ghost" && "bg-transparent text-white/80 hover:text-white",
        className
      )}
      {...props}
    />
  );
}
