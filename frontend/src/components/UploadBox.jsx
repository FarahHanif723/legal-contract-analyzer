import { useState, useRef } from "react";
import logoIllustration from "../assets/logo.png";

export default function UploadBox({ onAnalyze, isLoading }) {
  const [file, setFile] = useState(null);
  const [dragActive, setDragActive] = useState(false);
  const inputRef = useRef(null);
  const [contractType, setContractType] = useState("freelance");

  const handleFile = (selectedFile) => {
    if (!selectedFile) return;
    const ext = selectedFile.name.split(".").pop().toLowerCase();
    if (ext !== "pdf" && ext !== "docx") {
      alert("Please upload a PDF or DOCX file.");
      return;
    }
    setFile(selectedFile);
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setDragActive(false);
    handleFile(e.dataTransfer.files[0]);
  };

  return (
    <>
      {/* Hero section */}
      <div className="hero-card">
        <div className="hero-content">
          <div className="hero-eyebrow">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none">
              <path d="M12 2 3 6v6c0 5 3.8 9 9 10 5.2-1 9-5 9-10V6l-9-4Z" stroke="currentColor" strokeWidth="2" strokeLinejoin="round"/>
            </svg>
            AI-Powered Legal Analysis
          </div>

          <h1 className="hero-title">Understand Your Contracts with Confidence</h1>

          <p className="hero-description">
            Upload your contract and get a clear, plain-English breakdown
            of key terms, risks, obligations, and important clauses.
          </p>

          <div className="feature-badges">
            <div className="feature-badge">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none"><path d="M12 2v4M12 18v4M4.9 4.9l2.8 2.8M16.3 16.3l2.8 2.8M2 12h4M18 12h4M4.9 19.1l2.8-2.8M16.3 7.7l2.8-2.8" stroke="currentColor" strokeWidth="2" strokeLinecap="round"/></svg>
              AI-Powered Analysis
            </div>
            <div className="feature-badge">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none"><path d="m9 12 2 2 4-4" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/><circle cx="12" cy="12" r="9" stroke="currentColor" strokeWidth="2"/></svg>
              Plain English Explanation
            </div>
            <div className="feature-badge">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none"><path d="M12 2 4 5v6c0 5 3.4 8.5 8 9 4.6-.5 8-4 8-9V5l-8-3Z" stroke="currentColor" strokeWidth="2" strokeLinejoin="round"/></svg>
              Secure &amp; Private
            </div>
          </div>
        </div>

       <div className="hero-illustration">
  <img src={logoIllustration} alt="Secure contract analysis" className="hero-illustration-img" />
</div>
      </div>
      <div className="contract-type-selector">
  <label htmlFor="contractType" className="contract-type-label">
    What type of contract is this?
  </label>
  <select
    id="contractType"
    className="contract-type-select"
    value={contractType}
    onChange={(e) => setContractType(e.target.value)}
  >
    <option value="freelance">Freelance Agreement</option>
    <option value="rent">Rent Agreement</option>
    <option value="nda">NDA (Non-Disclosure Agreement)</option>
    <option value="employment">Employment Contract</option>
  </select>
</div>

      {/* Upload card */}
      <div
        className={`upload-card ${dragActive ? "upload-card--active" : ""} ${file ? "upload-card--filled" : ""}`}
        onDragOver={(e) => { e.preventDefault(); setDragActive(true); }}
        onDragLeave={() => setDragActive(false)}
        onDrop={handleDrop}
      >
        <input
          ref={inputRef}
          type="file"
          accept=".pdf,.docx"
          hidden
          onChange={(e) => handleFile(e.target.files[0])}
        />

        <div className="upload-icon-circle">
          <svg width="26" height="26" viewBox="0 0 24 24" fill="none">
            <path d="M12 16V6M12 6l-4 4M12 6l4 4" stroke="var(--accent)" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
            <path d="M5 17v1a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-1" stroke="var(--accent)" strokeWidth="2" strokeLinecap="round"/>
          </svg>
        </div>

        {file ? (
          <>
            <div className="upload-card-title">{file.name}</div>
            <div className="upload-card-sub">Ready to analyze</div>
          </>
        ) : (
          <>
            <div className="upload-card-title">Upload your contract</div>
            <div className="upload-card-sub">PDF or DOCX &middot; Drag and drop, or click to browse</div>
          </>
        )}

        <button type="button" className="browse-btn" onClick={() => inputRef.current.click()}>
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none"><path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2Z" stroke="currentColor" strokeWidth="2" strokeLinejoin="round"/></svg>
          {file ? "Choose a different file" : "Browse Files"}
        </button>

        <div className="security-note">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none"><rect x="5" y="11" width="14" height="9" rx="2" stroke="currentColor" strokeWidth="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3" stroke="currentColor" strokeWidth="2"/></svg>
          Your files are secure and encrypted. We never store your documents.
        </div>
      </div>

      <div className="analyze-section">
        <button
          className="btn-primary"
          disabled={!file || isLoading}
          onClick={() => onAnalyze(file, contractType)}
        >
          {isLoading ? "Analyzing…" : "Analyze Contract →"}
        </button>
        {!file && <div className="analyze-helper">Upload a contract first to get started</div>}
      </div>
    </>
  );
}