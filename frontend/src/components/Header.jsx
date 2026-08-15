export default function Header() {
  return (
    <header className="header">
      <div className="header-inner">
        <div className="logo">
          <div className="logo-mark">L</div>
          <span className="logo-text">LexiCheck</span>
        </div>
        <nav className="nav">
          <a href="#" className="nav-link">How it works</a>
          <a href="#" className="nav-link">Security</a>
        </nav>
      </div>
    </header>
  );
}