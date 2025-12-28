import { Card } from "@/components/ui/card";

interface MetricCardProps {
  label: string;
  value: string;
  trend: string;
}

export function MetricCard({ label, value, trend }: MetricCardProps) {
  return (
    <Card className="flex flex-col gap-3">
      <p className="text-xs uppercase tracking-[0.3em] text-muted">{label}</p>
      <p className="text-3xl font-semibold">{value}</p>
      <p className="text-sm text-aurora">{trend}</p>
    </Card>
  );
}
