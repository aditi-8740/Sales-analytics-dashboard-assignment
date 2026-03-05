import { BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid } from "recharts";

function CategoryChart({ data }) {
  return (
    <BarChart width={500} height={300} data={data}>
      <CartesianGrid strokeDasharray="3 3" />
      <XAxis dataKey="product" />
      <YAxis />
      <Tooltip />
      <Bar dataKey="amount" fill="#82ca9d" />
    </BarChart>
  );
}

export default CategoryChart;