import { useEffect } from "react";
import { Navigate, Route, Routes, useLocation } from "react-router-dom";
import Header from "./components/Header.jsx";
import Footer from "./components/Footer.jsx";
import Accueil from "./pages/Accueil.jsx";
import Evenements from "./pages/Evenements.jsx";
import Menu from "./pages/Menu.jsx";
import Livraison from "./pages/Livraison.jsx";
import useSite from "./useSite.js";

const TITRES = {
  "/": "Accueil",
  "/evenements": "Événements",
  "/menu": "Menu",
  "/livraison": "Menus en livraison",
};

// Une page désactivée dans l'admin renvoie vers l'accueil.
const siActive = (contenu, element) => (contenu ? element : <Navigate to="/" replace />);

export default function App() {
  const { data, erreur } = useSite();
  const location = useLocation();
  const { pathname } = location;

  useEffect(() => {
    document.title = `Britannia Pub - ${TITRES[pathname] || "Accueil"}`;
    window.scrollTo(0, 0);
  }, [pathname]);

  return (
    <>
      <Header onglets={data?.onglets} boutonAdmin={data?.bouton_admin} />
      <main>
        {erreur && <p className="chargement">Le site est momentanément indisponible.</p>}
        {!data && !erreur && <p className="chargement">Chargement…</p>}
        {data && (
          <div key={pathname} className="transition-page">
          <Routes location={location}>
            <Route path="/" element={<Accueil data={data.accueil} />} />
            <Route path="/evenements" element={siActive(data.evenements, <Evenements data={data.evenements} />)} />
            <Route path="/menu" element={siActive(data.menu, <Menu data={data.menu} />)} />
            <Route path="/livraison" element={siActive(data.livraison, <Livraison data={data.livraison} />)} />
            {/* Anciennes adresses du site statique */}
            <Route path="/index.html" element={<Navigate to="/" replace />} />
            <Route path="/evenements.html" element={<Navigate to="/evenements" replace />} />
            <Route path="/Britannia_Pub_Menu.html" element={<Navigate to="/menu" replace />} />
            <Route path="/menu_livraison.html" element={<Navigate to="/livraison" replace />} />
            <Route path="*" element={<Navigate to="/" replace />} />
          </Routes>
          </div>
        )}
      </main>
      <Footer reseaux={data?.reseaux || []} />
    </>
  );
}
