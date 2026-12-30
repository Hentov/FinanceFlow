import { useEffect, useState } from "react";
import { getSummary } from "./services/api";
import StatCard from "./components/StatCard";
import "./css/App.css"
import "./css/StatCard.css"

function formatMoney(number){
 return number.toLocaleString("en-US", {
  minimumFractionDigits: 2,
  maximumFractionDigits: 2,
})
}

function App() {

  const [summary, setSummary] = useState(null);
  const [error, setError] = useState(null);


  useEffect(() => {
    async function load() {
      try {
        setSummary(await getSummary());
      } catch (err) {
        setError(err.message);
      }
    }
    load();
  }, [])

  if (error) return <p>{error}</p>;
  if (!summary) return <p>Loading...</p>;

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
      <p>Charts go here</p>
  </main>
</div>

  </>)
}

export default App
