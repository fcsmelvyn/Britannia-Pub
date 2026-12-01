import { useCallback, useEffect, useState } from "react";

/** Visionneuse plein écran avec flèches et clavier (← → Échap). */
export default function Lightbox({ images, index, onClose }) {
  const [i, setI] = useState(index);
  const [visible, setVisible] = useState(false);

  const prev = useCallback(() => setI((n) => (n - 1 + images.length) % images.length), [images.length]);
  const next = useCallback(() => setI((n) => (n + 1) % images.length), [images.length]);

  useEffect(() => setVisible(false), [i]);

  // Bloque le défilement de la page tant que la visionneuse est ouverte
  useEffect(() => {
    const avant = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    return () => {
      document.body.style.overflow = avant;
    };
  }, []);

  useEffect(() => {
    const onKey = (e) => {
      if (e.key === "ArrowLeft") prev();
      if (e.key === "ArrowRight") next();
      if (e.key === "Escape") onClose();
    };
    document.addEventListener("keydown", onKey);
    return () => document.removeEventListener("keydown", onKey);
  }, [prev, next, onClose]);

  const stop = (fn) => (e) => {
    e.stopPropagation();
    fn();
  };

  return (
    <div className="lightbox" onClick={onClose}>
      <span className="close" onClick={stop(onClose)}>&times;</span>
      <img
        className="lightbox-image"
        src={images[i].src}
        alt={images[i].alt || "Image agrandie"}
        style={{ opacity: visible ? 1 : 0 }}
        onLoad={() => setVisible(true)}
        onClick={(e) => e.stopPropagation()}
      />
      {images.length > 1 && (
        <>
          <a className="prev" onClick={stop(prev)}>&#10094;</a>
          <a className="next" onClick={stop(next)}>&#10095;</a>
        </>
      )}
    </div>
  );
}
