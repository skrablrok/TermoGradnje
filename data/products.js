/* ============================================================
   KATALOG IZDELKOV — Termogradnje spletna trgovina
   ------------------------------------------------------------
   To datoteko ureja admin.html (izvoz → zamenjajte to datoteko
   v repozitoriju) ali pa jo uredite ročno.

   Polja izdelka:
   id      – unikatna oznaka (brez presledkov, šumnikov)
   name    – ime izdelka
   cat     – kategorija (poljubna; nove se pojavijo samodejno)
   temp    – maks. delovna temperatura v °C (število) ali null, če ni smiselna (npr. orodje)
   unit    – prodajna enota (npr. "vreča 25 kg")
   price   – cena BREZ DDV v EUR (število) ali null = "po ponudbi"
   badge   – "stock" (na zalogi) | "order" (po naročilu) | "own" (lastna proizvodnja)
   density – gostota / tehnični podatek (besedilo, lahko "—")
   desc    – kratek opis
   active  – true/false (false skrije izdelek iz trgovine)
   ============================================================ */
window.TG_DATA = {
  updated: "2026-08-21",
  currency: "EUR",
  vat: 0.22,
  freeShip: 500,
  orderEmail: "info@termogradnje.si",
  /* Formspree: ustvarite obrazec na https://formspree.io, prilepite
     endpoint sem (npr. "https://formspree.io/f/abcdwxyz").
     Če je prazno, se naročilo odda prek e-poštnega odjemalca. */
  formEndpoint: "",
  products: [
    { id: "tg1400", name: "Ognjevzdržni beton TG-1400", cat: "Betoni", temp: 1400, unit: "vreča 25 kg", price: 38.50, badge: "stock", density: "2.200 kg/m³", active: true,
      desc: "Univerzalni gosti ognjevzdržni beton za obloge industrijskih peči, kurišč in kanalov dimnih plinov." },
    { id: "tglw1100", name: "Izolacijski lahki beton TG-LW 1100", cat: "Betoni", temp: 1100, unit: "vreča 25 kg", price: 44.90, badge: "stock", density: "1.100 kg/m³", active: true,
      desc: "Lahki izolacijski beton z nizko toplotno prevodnostjo za podložne izolacijske sloje." },
    { id: "tgcast", name: "Samorazlivni beton TG-Cast 1600", cat: "Betoni", temp: 1600, unit: "vreča 25 kg", price: 62.00, badge: "order", density: "2.450 kg/m³", active: true,
      desc: "Nizkocementni samorazlivni beton za zahtevne monolitne obloge — livarne, ponovce, gorilniki." },
    { id: "sk34", name: "Šamotna opeka SK-34", cat: "Opeke", temp: 1350, unit: "kos · 230×114×64 mm", price: 2.85, badge: "stock", density: "2.100 kg/m³", active: true,
      desc: "Klasična šamotna opeka za zidane obloge peči, kaminov in dimnikov. Al₂O₃ ≥ 34 %." },
    { id: "vg60", name: "Visokoglinična opeka VG-60", cat: "Opeke", temp: 1500, unit: "kos · 230×114×64 mm", price: 6.40, badge: "stock", density: "2.500 kg/m³", active: true,
      desc: "Opeka z visoko vsebnostjo Al₂O₃ (60 %) za cone z višjimi temperaturami in obrabo." },
    { id: "jm23", name: "Izolacijska opeka JM-23", cat: "Opeke", temp: 1260, unit: "kos · 230×114×64 mm", price: 4.95, badge: "order", density: "480 kg/m³", active: true,
      desc: "Lahka porozna izolacijska opeka za zadnje izolacijske sloje — velik prihranek energije." },
    { id: "kv128", name: "Keramična vlakna — odeja 128", cat: "Izolacijski materiali", temp: 1260, unit: "rola · 7,3 m² (25 mm)", price: 89.00, badge: "stock", density: "128 kg/m³", active: true,
      desc: "Odeja iz keramičnih vlaken za tesnjenje, dilatacije in visokotemperaturno izolacijo." },
    { id: "kalsil", name: "Kalcij-silikatna plošča KS-1000", cat: "Plošče in moduli", temp: 1000, unit: "kos · 1000×500×50 mm", price: 27.50, badge: "stock", density: "240 kg/m³", active: true,
      desc: "Toga izolacijska plošča za podložno izolacijo peči, kotlov in dimnih kanalov." },
    { id: "verm800", name: "Vermikulitna plošča V-800", cat: "Plošče in moduli", temp: 800, unit: "kos · 1000×610×30 mm", price: 19.90, badge: "stock", density: "450 kg/m³", active: true,
      desc: "Ekonomična plošča za toplotno zaščito do 800 °C — kamini, kotli, industrijska vrata." },
    { id: "zblok", name: "Modul iz keramičnih vlaken Z-blok 1300", cat: "Plošče in moduli", temp: 1300, unit: "kos · 300×300×300 mm", price: 34.00, badge: "own", density: "190 kg/m³", active: true,
      desc: "Predkomprimiran modul za hitro montažo stropov in sten visokotemperaturnih peči." },
    { id: "tgm1500", name: "Ognjevzdržna malta TG-M 1500", cat: "Malte in kiti", temp: 1500, unit: "vreča 25 kg", price: 41.00, badge: "stock", density: "—", active: true,
      desc: "Zidarska malta za polaganje šamotnih in visokogliničnih opek s tankimi fugami." },
    { id: "tgk1200", name: "Ognjevzdržni kit TG-K 1200", cat: "Malte in kiti", temp: 1200, unit: "kartuša 310 ml", price: 12.80, badge: "stock", density: "—", active: true,
      desc: "Pripravljen kit za tesnjenje razpok, fug in prebojev v visokotemperaturnih oblogah." },
    { id: "vrv20", name: "Tesnilna vrvica iz keramičnih vlaken Ø20", cat: "Tesnila in tkanine", temp: 1100, unit: "tekoči meter", price: 6.20, badge: "stock", density: "—", active: true,
      desc: "Pletena tesnilna vrvica za vrata peči, kotlov in dimniške priključke." },
    { id: "ht750", name: "Tkanina iz steklenih vlaken HT-750", cat: "Tesnila in tkanine", temp: 750, unit: "m²", price: 14.50, badge: "order", density: "—", active: true,
      desc: "Tkanina za varilne zavese, kompenzatorje in toplotno zaščito instalacij." },
    { id: "al2o3", name: "Tehnična keramika — cevka Al₂O₃", cat: "Keramika", temp: 1700, unit: "kos · Ø15×300 mm", price: 8.90, badge: "own", density: "3.800 kg/m³", active: true,
      desc: "Visokočista aluminij-oksidna keramična cevka za termoelemente in gorilniške sisteme." },
    { id: "gorkamen", name: "Prefabriciran gorilniški kamen", cat: "Prefabrikati", temp: 1600, unit: "kos · po načrtu", price: null, badge: "own", density: "2.400 kg/m³", active: true,
      desc: "Vnaprej ulit in žgan gorilniški kamen po merah vašega gorilnika — iz lastne proizvodnje. Cena po ponudbi." },

    /* ---- Peči in oprema ---- */
    { id: "kp1200", name: "Komorna peč KP-1200 · 60 l", cat: "Peči in oprema", temp: 1200, unit: "kos", price: 4890.00, badge: "order", density: "230 V / 7 kW", active: true,
      desc: "Električna komorna peč s programskim regulatorjem — toplotna obdelava, žganje keramike, laboratoriji." },
    { id: "tpal300", name: "Talilna peč za aluminij TP-Al 300", cat: "Peči in oprema", temp: 1100, unit: "kos · po konfiguraciji", price: null, badge: "own", density: "kapaciteta 300 kg Al", active: true,
      desc: "Plinska talilna peč za aluminij s kompletno ognjevzdržno oblogo iz lastne proizvodnje. Cena po ponudbi." },
    { id: "sk450", name: "Sušilna komora SK-450", cat: "Peči in oprema", temp: 450, unit: "kos", price: 2350.00, badge: "order", density: "400 V / 9 kW · 250 l", active: true,
      desc: "Industrijska sušilna komora za sušenje oblog, elektrod in vzorcev do 450 °C." },
    { id: "g90", name: "Plinski gorilnik G-90", cat: "Peči in oprema", temp: 1600, unit: "kos", price: 1180.00, badge: "order", density: "30–90 kW", active: true,
      desc: "Modulirni plinski gorilnik za industrijske peči in sušilnice, z avtomatiko vžiga in nadzorom plamena." },

    /* ---- Cementi ---- */
    { id: "ca40", name: "Aluminatni cement CA-40", cat: "Cementi", temp: 1300, unit: "vreča 25 kg", price: 21.90, badge: "stock", density: "Al₂O₃ ≥ 40 %", active: true,
      desc: "Ognjevzdržni aluminatni cement za pripravo betonov in malt do 1300 °C." },
    { id: "ca70", name: "Aluminatni cement CA-70", cat: "Cementi", temp: 1650, unit: "vreča 25 kg", price: 48.00, badge: "order", density: "Al₂O₃ ≥ 70 %", active: true,
      desc: "Visokočisti aluminatni cement za najzahtevnejše ognjevzdržne betone do 1650 °C." },
    { id: "cem425", name: "Portlandski cement CEM I 42,5 R", cat: "Cementi", temp: null, unit: "vreča 25 kg", price: 4.20, badge: "stock", density: "42,5 R", active: true,
      desc: "Klasični gradbeni cement za temelje, podlage in splošna betonska dela ob montaži." },

    /* ---- Orodje ---- */
    { id: "pirometer", name: "Digitalni pirometer IR-1600", cat: "Orodje", temp: 1600, unit: "kos", price: 249.00, badge: "stock", density: "merilno območje do 1600 °C", active: true,
      desc: "Brezkontaktno IR merjenje temperature oblog, talin in dimnih plinov z nastavljivo emisivnostjo." },
    { id: "mesalnik", name: "Mešalnik za beton 140 l", cat: "Orodje", temp: null, unit: "kos", price: 389.00, badge: "order", density: "230 V / 650 W", active: true,
      desc: "Prekucni mešalnik za pripravo ognjevzdržnih betonov in malt na gradbišču." },
    { id: "vibigla", name: "Vibracijska igla VI-38", cat: "Orodje", temp: null, unit: "kos", price: 159.00, badge: "order", density: "Ø38 mm · 3 m gibka gred", active: true,
      desc: "Za zgoščevanje samorazlivnih in vibriranih ognjevzdržnih betonov brez zračnih žepov." },
    { id: "zlica", name: "Zidarska žlica za šamot", cat: "Orodje", temp: null, unit: "kos", price: 12.90, badge: "stock", density: "nerjavno jeklo · 180 mm", active: true,
      desc: "Ozka zidarska žlica za natančno polaganje šamotnih opek s tankimi fugami." },
    { id: "rokavice", name: "Zaščitne rokavice HT-500", cat: "Orodje", temp: 500, unit: "par", price: 24.90, badge: "stock", density: "aramid/usnje", active: true,
      desc: "Toplotno odporne rokavice za delo ob vročih površinah do 500 °C." },
    { id: "rezplosca", name: "Diamantna rezalna plošča Ø230", cat: "Orodje", temp: null, unit: "kos", price: 34.50, badge: "stock", density: "Ø230 × 22,2 mm", active: true,
      desc: "Za suho rezanje šamotnih in visokogliničnih opek ter izolacijskih plošč." }
  ]
};
