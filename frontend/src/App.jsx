import { useEffect } from "react";
import { getSummary } from "./services/api";
function App() {

  useEffect(() => {
    async function load() {
      const data = await getSummary();
      console.log(data);
    }
    load();
  }, [])

  return (<>
    <header>
      <h1>FinanceFlow</h1>
      <p>FinanceFlow makes tracking your money easy</p>
    </header>


  </>)
}

export default App
