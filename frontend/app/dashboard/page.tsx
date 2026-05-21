const cards = [
  { label: "Assets", value: "1,248" },
  { label: "Exposed Services", value: "92" },
  { label: "Critical Paths", value: "14" },
  { label: "High Risk Findings", value: "27" },
];

export default function DashboardPage() {
  return (
    <section>
      <h1 className="mb-6 text-2xl font-semibold">Security Operations Dashboard</h1>
      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        {cards.map((card) => (
          <article key={card.label} className="rounded-lg border border-slate-800 bg-slate-900 p-4">
            <p className="text-sm text-slate-400">{card.label}</p>
            <p className="mt-2 text-2xl font-bold text-cyan-400">{card.value}</p>
          </article>
        ))}
      </div>
    </section>
  );
}
