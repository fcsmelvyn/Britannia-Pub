import { useEffect, useState } from "react";
import { NavLink, useLocation } from "react-router-dom";

const PAR_DEFAUT = [{ chemin: "/", nom: "Accueil" }];

function IconeAdmin() {
  return (
    <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">
      <path
        fill="currentColor"
        d="M12 1 3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4Zm0 5a3 3 0 1 1 0 6 3 3 0 0 1 0-6Zm0 14.2c-2.5-.8-4.6-2.6-5.8-4.9 1.4-1.3 3.6-2.1 5.8-2.1s4.4.8 5.8 2.1c-1.2 2.3-3.3 4.1-5.8 4.9Z"
      />
    </svg>
  );
}

export default function Header({ onglets, boutonAdmin }) {
  const [ouvert, setOuvert] = useState(false);
  const { pathname } = useLocation();

  useEffect(() => setOuvert(false), [pathname]); // referme le menu mobile

  return (
    <header>
      <div className="entete">
        <button
          className={`burger${ouvert ? " ouvert" : ""}`}
          aria-label={ouvert ? "Fermer le menu" : "Ouvrir le menu"}
          aria-expanded={ouvert}
          onClick={() => setOuvert((o) => !o)}
        >
          <span /><span /><span />
        </button>

        <nav className={ouvert ? "ouvert" : ""}>
          <div className="lien">
            {(onglets || PAR_DEFAUT).map((o) => (
              <NavLink key={o.chemin} to={o.chemin} end>
                <strong>{o.nom}</strong>
              </NavLink>
            ))}
          </div>
        </nav>

        {boutonAdmin && (
          <a className="bouton-admin" href="/admin/" title="Administration du site">
            <IconeAdmin />
            <span>Admin</span>
          </a>
        )}
      </div>
    </header>
  );
}
