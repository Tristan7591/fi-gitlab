import { useEffect, useState } from "react";
import { fetchNews } from "../api";
interface Props { ticker: string; }
export default function NewsFeed({ ticker }: Props) {
  const [items, setItems] = useState<any[]>([]);
  useEffect(() => { fetchNews(ticker).then(setItems); }, [ticker]);
  return (
    <ul className="space-y-2 mt-4 h-64 overflow-y-auto">
      {items.map((n) => (
        <li key={n.link} className="bg-gray-800 p-2 rounded text-sm hover:bg-gray-700">
          <a href={n.link} target="_blank" rel="noreferrer">{n.title}</a>
          <span className="block text-gray-400 text-xs">{new Date(n.time).toLocaleString()}</span>
        </li>
      ))}
    </ul>
  );
}