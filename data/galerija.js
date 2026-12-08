/* =====================================================================
   GALERIJA — edini vir slik za razdelek »Galerija« na naslovnici
   in za podstran galerija.html.

   Dodajanje fotografije: kopirajte sliko v mapo slike/galerija/
   (priporočeno: JPG, daljša stranica ~1600 px, < 400 KB) in dodajte
   vrstico spodaj. Vrstni red v seznamu = vrstni red na strani;
   prvih 6 se prikaže na naslovnici.

   viz: true  → slika je 3D vizualizacija (na sliki se izpiše oznaka).
   Trenutno so v galeriji le vizualizacije kot ZAČASNE ograde —
   zamenjajte jih s fotografijami z vaših projektov.
   ===================================================================== */
window.GALERIJA = [
  { src: "slike/viz/voz.jpg",       naslov: "Voz peči z vročim vložkom",          kategorija: "Industrijske peči", viz: true },
  { src: "slike/viz/obok.jpg",      naslov: "Obok iz ognjevzdržne opeke",         kategorija: "Obzidave",          viz: true },
  { src: "slike/viz/sloji.jpg",     naslov: "Sloji obloge: opeka, izolacija, jeklo", kategorija: "Obzidave",       viz: true },
  { src: "slike/viz/gorilnik.jpg",  naslov: "Gorilnik in dovod zraka",            kategorija: "Oprema",            viz: true },
  { src: "slike/viz/zunanjost.jpg", naslov: "Vozna peč v proizvodni hali",        kategorija: "Industrijske peči", viz: true },
  { src: "slike/viz/obloga.jpg",    naslov: "Prerez stene peči med obratovanjem", kategorija: "Vzdrževanje",       viz: true }
];
