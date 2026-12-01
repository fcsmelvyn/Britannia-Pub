import { useState } from "react";
import Lightbox from "../components/Lightbox.jsx";

export default function Menu({ data }) {
  const [ouverte, setOuverte] = useState(null);
  const images = data.images.map((im) => ({ src: im.image, alt: im.description }));

  return (
    <div className="page-menu">
      <section className="titre">
        <h1>{data.titre}</h1>
      </section>

      <div className="formules">
        {data.images.map((im, i) => (
          <img
            key={im.id}
            src={im.image}
            alt={im.description}
            className="menu-img"
            loading="lazy"
            onClick={() => setOuverte(i)}
          />
        ))}
      </div>

      {ouverte !== null && <Lightbox images={images} index={ouverte} onClose={() => setOuverte(null)} />}
    </div>
  );
}
