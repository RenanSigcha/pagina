import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";

const products = [
  { name: "Refrigeradora Frost", category: "Electrodomésticos", contado1: "$650", contado2: "$690" },
  { name: "Moto Urban 125", category: "Motocicletas", contado1: "$1,100", contado2: "$1,150" },
  { name: "Televisor 55''", category: "Electrodomésticos", contado1: "$540", contado2: "$570" }
];

export default function ProductsPage() {
  return (
    <div className="space-y-6">
      <Card className="flex items-center justify-between">
        <div>
          <h3 className="text-lg font-semibold">Productos</h3>
          <p className="text-sm text-muted">Clasificación y precios de contado.</p>
        </div>
        <Button>Nuevo producto</Button>
      </Card>
      <Card>
        <table className="w-full text-sm">
          <thead className="text-muted">
            <tr>
              <th className="text-left pb-3">Producto</th>
              <th className="text-left pb-3">Categoría</th>
              <th className="text-left pb-3">Contado 1</th>
              <th className="text-left pb-3">Contado 2</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-white/5">
            {products.map((product) => (
              <tr key={product.name}>
                <td className="py-3">{product.name}</td>
                <td className="py-3">{product.category}</td>
                <td className="py-3">{product.contado1}</td>
                <td className="py-3">{product.contado2}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </Card>
    </div>
  );
}
