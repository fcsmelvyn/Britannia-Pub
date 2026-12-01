/** Affiche un texte où **mot** devient <strong>mot</strong>. */
export default function TexteRiche({ texte }) {
  return texte.split(/(\*\*[^*]+\*\*)/g).map((morceau, i) =>
    morceau.startsWith("**") && morceau.endsWith("**") ? (
      <strong key={i}>{morceau.slice(2, -2)}</strong>
    ) : (
      morceau
    )
  );
}
