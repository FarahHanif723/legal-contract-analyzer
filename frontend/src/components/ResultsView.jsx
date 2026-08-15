import RiskBadge from "./RiskBadge";

function overallStatus(riskyCount) {
  if (riskyCount >= 3) return { level: "high", label: "High Risk", note: "Several clauses need attention before signing." };
  if (riskyCount >= 1) return { level: "medium", label: "Medium Risk", note: "A few clauses could be improved." };
  return { level: "low", label: "Low Risk", note: "This contract looks reasonably balanced." };
}

export default function ResultsView({ data, onReset }) {
  const risky = data.results.filter((c) => c.verdict === "risky");
  const fair = data.results.filter((c) => c.verdict === "fair");
  const status = overallStatus(risky.length);

  return (
    <section className="results">
      <div className="results-topbar">
        <div>
          <div className="results-filename">{data.filename}</div>
          <h2 className="results-heading">Contract Review</h2>
        </div>
        <button className="btn-ghost" onClick={onReset}>Analyze another contract</button>
      </div>

      <div className="status-card">
        <div className="status-card-left">
          <RiskBadge level={status.level} />
          <div className="status-card-note">{status.note}</div>
        </div>
        <div className="status-card-stats">
          <div className="stat">
            <div className="stat-number">{data.total_clauses}</div>
            <div className="stat-label">Clauses reviewed</div>
          </div>
          <div className="stat">
            <div className="stat-number">{risky.length}</div>
            <div className="stat-label">Flagged as risky</div>
          </div>
          <div className="stat">
            <div className="stat-number">{fair.length}</div>
            <div className="stat-label">Fair clauses</div>
          </div>
        </div>
      </div>

      {risky.length > 0 && (
        <div className="section">
          <h3 className="section-heading">Key Risks</h3>
          <div className="finding-list">
            {risky.map((c, i) => (
              <div key={i} className="finding-row">
                <RiskBadge level={c.risk_level} />
                <div className="finding-body">
                  <div className="finding-title">{c.clause_title}</div>
                  <div className="finding-explanation">{c.explanation}</div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {fair.length > 0 && (
        <div className="section">
          <h3 className="section-heading">Favorable Clauses</h3>
          <div className="finding-list">
            {fair.map((c, i) => (
              <div key={i} className="finding-row">
                <RiskBadge level="low" />
                <div className="finding-body">
                  <div className="finding-title">{c.clause_title}</div>
                  <div className="finding-explanation">{c.explanation}</div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      <div className="section">
        <h3 className="section-heading">Full Clause-by-Clause Review</h3>
        <div className="document-panel">
          {data.results.map((c, i) => (
            <div key={i} className="document-clause">
              <div className="document-clause-header">
                <span className="document-clause-number">{String(i + 1).padStart(2, "0")}</span>
                <span className="document-clause-title">{c.clause_title}</span>
                <RiskBadge level={c.verdict === "risky" ? c.risk_level : (c.verdict === "fair" ? "low" : "none")} />
              </div>
              <p className="document-clause-text">{c.clause_text}</p>
              <div className="ai-explanation">
                <div className="ai-explanation-label">AI Explanation</div>
                <p className="ai-explanation-text">{c.explanation}</p>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}