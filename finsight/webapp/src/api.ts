export const API_BASE = import.meta.env.VITE_API_URL || "";
export function fetchNews(ticker: string) {
  return fetch(`${API_BASE}/news?ticker=${ticker}`).then((r) => r.json());
}
export function fetchRF() {
  return fetch(`${API_BASE}/riskfree`).then((r) => r.json());
}