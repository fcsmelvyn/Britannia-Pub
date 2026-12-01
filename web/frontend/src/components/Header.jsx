import { Link } from "react-router-dom";

export default function Header() {
  return (
    <header>
      <nav>
        <div className="lien">
          <Link to="/"><strong>Accueil</strong></Link>
          <Link to="/evenements"><strong>Evénements</strong></Link>
        </div>
      </nav>
    </header>
  );
}
