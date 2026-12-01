import { useState } from "react";
import Lightbox from "../components/Lightbox.jsx";
import TexteRiche from "../components/TexteRiche.jsx";

export default function Livraison({ data }) {
  const [ouverte, setOuverte] = useState(null);
  const images = data.images.map((im) => ({ src: im.image, alt: im.description }));

  return (
    <div className="page-livraison">
      <section className="intro">
        <h1>{data.titre}</h1>
        {data.intro && <p><TexteRiche texte={data.intro} /></p>}
      </section>

      <section className="platform-section">
        <div className="platform-header">
          {data.logo && <img src={data.logo} alt="Uber Eats et Smood" />}
          {data.sous_titre && <h2>{data.sous_titre}</h2>}
        </div>

        <div className="photo-grid">
          {data.images.map((im, i) => (
            <img key={im.id} src={im.image} alt={im.description} loading="lazy" onClick={() => setOuverte(i)} />
          ))}
        </div>
      </section>

      {ouverte !== null && <Lightbox images={images} index={ouverte} onClose={() => setOuverte(null)} />}
    </div>
  );
}
