import { LineChart, Line, XAxis, YAxis, Tooltip, CartesianGrid } from "recharts";

function RevenueChart({ data }) {
  return (
    <LineChart width={500} height={300} data={data}>
      <CartesianGrid strokeDasharray="3 3" />
      <XAxis dataKey="order_year_month" />
      <YAxis />
      <Tooltip />
      <Line type="monotone" dataKey="amount" stroke="#8884d8" />
    </LineChart>
  );
}

export default RevenueChart;