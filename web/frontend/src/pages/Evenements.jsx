import { useState } from "react";
import Lightbox from "../components/Lightbox.jsx";

function Affiches({ liste, onOpen, decalage }) {
  if (!liste.length) return null;
  return (
    <section className="evenements-section-photos">
      <div className="grid-evenements">
        {liste.map((e, i) => (
          <img key={e.id} src={e.image} alt={e.titre} className="programme" onClick={() => onOpen(decalage + i)} />
        ))}
      </div>
    </section>
  );
}

export default function Evenements({ data }) {
  const [ouverte, setOuverte] = useState(null);
  const annuels = data.annuels?.liste || [];
  const aVenir = data.a_venir?.liste || [];
  const images = [...annuels, ...aVenir].map((e) => ({ src: e.image, alt: e.titre }));

  return (
    <div className="page-evenements">
      {data.annuels && (
        <>
          <section className="titre">
            <h1>{data.annuels.titre}</h1>
          </section>
          <Affiches liste={annuels} onOpen={setOuverte} decalage={0} />
        </>
      )}

      {data.a_venir && (
        <section className="evenements-a-venir">
          <h2>{data.a_venir.titre}</h2>
          {aVenir.length ? (
            <Affiches liste={aVenir} onOpen={setOuverte} decalage={annuels.length} />
          ) : (
            <p className="aucun">Restez connectés, de nouveaux événements arrivent bientôt !</p>
          )}
        </section>
      )}

      {ouverte !== null && <Lightbox images={images} index={ouverte} onClose={() => setOuverte(null)} />}
    </div>
  );
}
