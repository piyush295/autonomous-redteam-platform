const links = ["dashboard", "assets", "attack-graph", "findings", "risk-analytics", "ai-insights", "settings", "audit-logs"];

export function Sidebar() {
  return (
    <aside className="w-64 border-r border-slate-800 p-4">
      <h2 className="mb-4 text-sm font-semibold uppercase tracking-wide text-cyan-400">ARTP</h2>
      <ul className="space-y-2 text-sm text-slate-300">
        {links.map((link) => (
          <li key={link}>
            <a href={`/${link}`} className="block rounded px-2 py-1 hover:bg-slate-800">
              {link}
            </a>
          </li>
        ))}
      </ul>
    </aside>
  );
}
