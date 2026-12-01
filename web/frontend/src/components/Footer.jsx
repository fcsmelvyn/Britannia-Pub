const ICONES = {
  maps: { src: "/icons/logo_maps.svg", alt: "Logo maps" },
  facebook: { src: "/icons/logo-facebook.svg", alt: "Logo facebook" },
  instagram: { src: "/icons/instagram.svg", alt: "Logo Instagram" },
};

export default function Footer({ reseaux }) {
  return (
    <footer>
      <div>
        {reseaux.map((r) => (
          <a key={r.type} target="_blank" rel="noopener noreferrer" href={r.url} className="lien-icone">
            <img src={ICONES[r.type].src} alt={ICONES[r.type].alt} />
          </a>
        ))}
      </div>
    </footer>
  );
}
