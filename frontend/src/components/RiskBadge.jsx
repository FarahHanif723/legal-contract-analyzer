const CONFIG = {
  high: { label: "High risk", className: "badge badge--high" },
  medium: { label: "Medium risk", className: "badge badge--medium" },
  low: { label: "Low risk", className: "badge badge--low" },
  none: { label: "Neutral", className: "badge badge--neutral" },
};

export default function RiskBadge({ level }) {
  const c = CONFIG[level] || CONFIG.none;
  return <span className={c.className}>{c.label}</span>;
}