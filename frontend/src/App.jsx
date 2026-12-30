import { useEffect, useState } from "react";
import { getSummary } from "./services/api";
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
    <header>
      <h1>FinanceFlow</h1>
      <p>FinanceFlow makes tracking your money easy</p>
      <p>Income: {summary.income} </p>
      <p>Expenses: {summary.expenses}</p>
      <p>Net cash flow: {summary.net_cash_flow}</p>
      <p>Transactions: {summary.transactions}</p>
    </header>


  </>)
}

export default App
