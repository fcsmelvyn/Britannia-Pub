import { useEffect } from "react";
import { Navigate, Route, Routes, useLocation } from "react-router-dom";
import Header from "./components/Header.jsx";
import Footer from "./components/Footer.jsx";
import Accueil from "./pages/Accueil.jsx";
import Evenements from "./pages/Evenements.jsx";
import useSite from "./useSite.js";

const TITRES = { "/": "Accueil", "/evenements": "Événements" };

export default function App() {
  const { data, erreur } = useSite();
  const { pathname } = useLocation();

  useEffect(() => {
    document.title = `Britannia Pub - ${TITRES[pathname] || "Accueil"}`;
    window.scrollTo(0, 0);
  }, [pathname]);

  return (
    <>
      <Header />
      <main>
        {erreur && <p className="chargement">Le site est momentanément indisponible.</p>}
        {!data && !erreur && <p className="chargement">Chargement…</p>}
        {data && (
          <Routes>
            <Route path="/" element={<Accueil data={data.accueil} />} />
            <Route path="/evenements" element={<Evenements data={data.evenements} />} />
            {/* Anciennes adresses du site statique */}
            <Route path="/index.html" element={<Navigate to="/" replace />} />
            <Route path="/evenements.html" element={<Navigate to="/evenements" replace />} />
            <Route path="*" element={<Navigate to="/" replace />} />
          </Routes>
        )}
      </main>
      <Footer reseaux={data?.reseaux || []} />
    </>
  );
}
