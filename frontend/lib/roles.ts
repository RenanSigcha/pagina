export type Role = "admin" | "supervisor" | "vendedor" | "cobrador";

export const roleLabels: Record<Role, string> = {
  admin: "Administrador",
  supervisor: "Supervisor",
  vendedor: "Vendedor",
  cobrador: "Cobrador"
};

export const roleVisibility: Record<Role, string[]> = {
  admin: ["dashboard", "customers", "products", "inventory", "credits", "payments", "reports"],
  supervisor: ["dashboard", "customers", "products", "inventory", "credits", "payments", "reports"],
  vendedor: ["dashboard", "customers", "products", "inventory", "credits"],
  cobrador: ["dashboard", "customers", "credits", "payments", "reports"]
};
