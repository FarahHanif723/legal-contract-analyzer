const VERDICT_STYLES = {
  risky: { label: "Risky", stamp: "stamp--risky" },
  fair: { label: "Fair", stamp: "stamp--fair" },
  neutral: { label: "Neutral", stamp: "stamp--neutral" },
};

export default function ClauseCard({ clause, index }) {
  const style = VERDICT_STYLES[clause.verdict] || VERDICT_STYLES.neutral;

  return (
    <article className={`clause-card clause-card--${clause.verdict}`}>
      <div className="clause-card-main">
        <div className="clause-number">{String(index + 1).padStart(2, "0")}</div>
        <div className="clause-body">
          <h3 className="clause-title">{clause.clause_title}</h3>
          <p className="clause-text">{clause.clause_text}</p>
          <p className="clause-explanation">{clause.explanation}</p>
        </div>
      </div>
      <div className={`stamp ${style.stamp}`}>
        {style.label}
        {clause.risk_level !== "none" && (
          <span className="stamp-level"> · {clause.risk_level}</span>
        )}
      </div>
    </article>
  );
}