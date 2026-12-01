import { Link } from "react-router-dom";

const PAR_DEFAUT = [{ chemin: "/", nom: "Accueil" }];

export default function Header({ onglets, boutonAdmin }) {
  return (
    <header>
      <nav>
        <div className="lien">
          {(onglets || PAR_DEFAUT).map((o) => (
            <Link key={o.chemin} to={o.chemin}><strong>{o.nom}</strong></Link>
          ))}
        </div>
      </nav>
      {boutonAdmin && (
        <a className="bouton-admin" href="/admin/" title="Administration du site">
          Admin
        </a>
      )}
    </header>
  );
}
