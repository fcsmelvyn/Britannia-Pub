import { useEffect, useState } from "react";

let cache = null;

/** Charge le contenu du site depuis l'API Django (une seule fois). */
export default function useSite() {
  const [data, setData] = useState(cache);
  const [erreur, setErreur] = useState(null);

  useEffect(() => {
    if (cache) return;
    fetch("/api/site/")
      .then((r) => {
        if (!r.ok) throw new Error(r.statusText);
        return r.json();
      })
      .then((d) => {
        cache = d;
        setData(d);
      })
      .catch(setErreur);
  }, []);

  return { data, erreur };
}
