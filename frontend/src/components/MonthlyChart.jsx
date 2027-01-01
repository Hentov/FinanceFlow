import { BarChart, Bar, XAxis, YAxis, Tooltip, Legend, ResponsiveContainer } from "recharts";
import { formatMoney } from "../../utils/formatMoney";
function MonthlyChart(props) {
  return (
    <ResponsiveContainer width="100%" height={300}>
      <BarChart data={props.data}>
        <XAxis dataKey="date" />
        <YAxis />
       <Tooltip formatter={formatMoney} />
        <Legend />
        <Bar dataKey="expense" name="Expenses" fill="#1D4ED8" />
        <Bar dataKey="income"  name="Income" fill="#F0A052" />
      </BarChart>
    </ResponsiveContainer>
  );
}
export default MonthlyChart