import { useState } from "react";
import Lightbox from "../components/Lightbox.jsx";
import TexteRiche from "../components/TexteRiche.jsx";

export default function Accueil({ data }) {
  const [ouverte, setOuverte] = useState(null);
  const images = data.photos.map((p) => ({ src: p.image, alt: p.description }));
  const { underbrit, contact } = data;

  return (
    <>
      {data.logo && (
        <section className="accueil-photos">
          <div>
            <img src={data.logo} alt="logo arrière plan" />
          </div>
        </section>
      )}

      {data.titre && (
        <section className="titre">
          <h1>{data.titre}</h1>
        </section>
      )}

      {data.photos.length > 0 && (
        <section className="evenements-section-photos">
          <div className="grid-portraits">
            {data.photos.map((p, i) => (
              <a
                key={p.id}
                href={p.image}
                className="lien-conteneur-photo"
                onClick={(e) => {
                  e.preventDefault();
                  setOuverte(i);
                }}
              >
                <img src={p.image} alt={p.description} loading="lazy" />
                <div className="photo-hover">Voir la photo</div>
              </a>
            ))}
          </div>
        </section>
      )}

      {underbrit && (
        <section className="underbrit-section">
          <h2>{underbrit.titre}</h2>
          <div className="underbrit-content">
            <div className="underbrit-text">
              {underbrit.paragraphes.map((t, i) => (
                <p key={i}><TexteRiche texte={t} /></p>
              ))}
            </div>
            {underbrit.image && (
              <div className="underbrit-image">
                <img src={underbrit.image} alt="Salle Underbrit privatisable" loading="lazy" />
              </div>
            )}
          </div>
        </section>
      )}

      {contact && (
        <section id="contact" className="contact-section">
          <h2>{contact.titre}</h2>
          <div className="contact-info">
            {contact.adresse && (
              <div className="info-block">
                <h3>📍 Adresse</h3>
                <p>{contact.adresse}</p>
              </div>
            )}
            {contact.telephone && (
              <div className="info-block">
                <h3>📞 Téléphone</h3>
                <p><a href={`tel:+41${contact.telephone.replace(/\D/g, "").replace(/^0/, "")}`}>{contact.telephone}</a></p>
              </div>
            )}
            {contact.email && (
              <div className="info-block">
                <h3>📩 Email</h3>
                <p><a href={`mailto:${contact.email}`}>{contact.email}</a></p>
              </div>
            )}
            {contact.horaires && (
              <div className="info-block">
                <h3>🕒 Horaires</h3>
                <p>
                  {contact.horaires.map((l, i) => (
                    <span key={i}>{l}<br /></span>
                  ))}
                </p>
              </div>
            )}
          </div>
        </section>
      )}

      {data.carte && (
        <div className="google-maps">
          <iframe
            title="Carte Britannia Pub"
            src={data.carte}
            allowFullScreen
            loading="lazy"
            referrerPolicy="no-referrer-when-downgrade"
          />
        </div>
      )}

      {ouverte !== null && <Lightbox images={images} index={ouverte} onClose={() => setOuverte(null)} />}
    </>
  );
}
