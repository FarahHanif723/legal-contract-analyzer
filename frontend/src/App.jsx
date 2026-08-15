import { useState } from "react";
import UploadBox from "./components/UploadBox";
import ResultsView from "./components/ResultsView";
import { analyzeContract } from "./api/api";
import "./App.css";

function App() {
  const [result, setResult] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

 const handleAnalyze = async (file, contractType) => {
  setIsLoading(true);
  setError(null);
  try {
    const data = await analyzeContract(file, contractType);
    setResult(data);
  } catch (err) {
    setError(err.message);
  } finally {
    setIsLoading(false);
  }
};

  return (
    <div className="app-shell">
      <header className="app-header">
      </header>

      <main className="app-main">
        {!result ? (
          <UploadBox onAnalyze={handleAnalyze} isLoading={isLoading} />
        ) : (
          <ResultsView data={result} onReset={() => setResult(null)} />
        )}
        {error && <div className="error-banner">{error}</div>}
      </main>
    </div>
  );
}

export default App;