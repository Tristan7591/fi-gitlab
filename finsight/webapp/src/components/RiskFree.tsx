import { useEffect, useState } from "react";
import { fetchRF } from "../api";
export default function RiskFree() {
  const [rate, setRate] = useState<number | null>(null);
  useEffect(() => { fetchRF().then((d) => setRate(d.rate)); }, []);
  if (rate === null) return null;
  return <div className="text-green-400 font-bold">Risk‑free (US 1Y): {rate.toFixed(2)} %</div>;
}