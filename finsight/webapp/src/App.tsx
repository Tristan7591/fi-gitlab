import { useState } from "react";
import TickerSelect from "./components/TickerSelect";
import Chart from "./components/Chart";
import NewsFeed from "./components/NewsFeed";
import RiskFree from "./components/RiskFree";

export default function App() {
  const [ticker, setTicker] = useState("AAPL");
  return (
    <div className="min-h-screen bg-gray-900 text-gray-100 p-4 font-sans">
      <header className="flex items-center justify-between">
        <h1 className="text-2xl font-bold">FinSight Dashboard</h1>
        <TickerSelect onChange={setTicker} />
        <RiskFree />
      </header>
      <main className="grid grid-cols-2 gap-8 mt-6">
        <div>
          <h2 className="font-semibold mb-2">{ticker} price (real‑time)</h2>
          <Chart ticker={ticker} />
        </div>
        <div>
          <h2 className="font-semibold mb-2">News feed</h2>
          <NewsFeed ticker={ticker} />
        </div>
      </main>
    </div>
  );
}