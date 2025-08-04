import { useEffect, useState } from "react";
import { LineChart, Line, XAxis, YAxis, Tooltip } from "recharts";
interface Props { ticker: string; }
export default function Chart({ ticker }: Props) {
  const [data, setData] = useState<any[]>([]);
  useEffect(() => {
    const ws = new WebSocket(`${location.protocol === "https:" ? "wss" : "ws"}://${location.host}/ws/quotes/${ticker}`);
    ws.onmessage = (e) => {
      const p = JSON.parse(e.data);
      setData((d) => [...d.slice(-100), { ts: p.ts, price: p.price }]);
    };
    return () => ws.close();
  }, [ticker]);
  return (
    <LineChart width={600} height={300} data={data} className="mt-4">
      <XAxis dataKey="ts" hide />
      <YAxis domain={["auto", "auto"]} />
      <Tooltip />
      <Line type="monotone" dataKey="price" strokeWidth={2} dot={false} />
    </LineChart>
  );
}