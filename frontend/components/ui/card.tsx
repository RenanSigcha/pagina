import type React from "react";

import { clsx } from "clsx";

export function Card({ className, ...props }: React.HTMLAttributes<HTMLDivElement>) {
  return <div className={clsx("glass rounded-3xl p-6", className)} {...props} />;
}
