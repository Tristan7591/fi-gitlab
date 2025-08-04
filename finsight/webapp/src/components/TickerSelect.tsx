import { useState } from "react";
interface Props { onChange: (t: string) => void; }
export default function TickerSelect({ onChange }: Props) {
  const [t, setT] = useState("AAPL");
  return (
    <select
      className="bg-gray-800 text-white p-2 rounded"
      value={t}
      onChange={(e) => { setT(e.target.value); onChange(e.target.value); }}
    >
      { ["AAPL", "MSFT", "SPY"].map((k) => <option key={k}>{k}</option>) }
    </select>
  );
}