import { useEffect, useState } from "react";
import { getMonthly, getSummary } from "./services/api";

import StatCard from "./components/StatCard";
import MonthlyChart from "./components/MonthlyChart";

import "./css/App.css"
import "./css/StatCard.css"
import { formatMoney } from "../utils/formatMoney";

function App() {

  const [summary, setSummary] = useState(null);
  const [error, setError] = useState(null);
  const [monthly, setMonthly] = useState(null);


  useEffect(() => {
    async function load() {
      try {
        setSummary(await getSummary());
        setMonthly(await getMonthly());
      } catch (err) {
        setError(err.message);
      }
    }
    load();
  }, [])

  if (error) return <p>{error}</p>;
  if (!summary || !monthly) return <p>Loading...</p>;

  return (<>
<div className="layout">
  <aside className="sidebar">
      <h1 className="sidebar-title">FinanceFlow</h1>
      <p className="sidebar-text">FinanceFlow makes tracking your money easy</p>
      <StatCard label = "Income" value = {formatMoney(summary.income)}/>
      <StatCard label = "Expenses" value = {formatMoney(summary.expenses)}/>
      <StatCard label = "Net cash flow" value = {formatMoney(summary.net_cash_flow)}/>
      <StatCard label = "Transactions" value = {summary.transactions}/>
  </aside>
  <main className="content">
      <h2>Monthly cash flow</h2>
      <MonthlyChart data = {monthly}/>
  </main>
</div>

  </>)
}

export default App
