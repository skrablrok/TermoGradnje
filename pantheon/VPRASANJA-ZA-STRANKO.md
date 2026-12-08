# Vprašanja za Termogradnje — povezava PANTHEON → spletna stran

Cilj: artikli iz PANTHEON-a se samodejno prikažejo na strani **Izdelki** (vsako noč ali na klik).
Pri vprašanjih, označenih s ⚙, bo stranka verjetno poklicala svojega **Datalab partnerja** (podjetje, ki jim vzdržuje PANTHEON). Prosite jih, da vam ga dajo v kontakt.

---

## 1. PANTHEON in dostop ⚙

1. Katero različico PANTHEON-a imate? (PANTHEON, Enterprise, Manufacture, Web/oblak … in številka različice)
2. Kje teče PANTHEON: na **vašem strežniku v podjetju** ali v **oblaku pri Datalabu/partnerju**?
3. Ali imate že nameščen in licenciran **PANTHEON Web Service (PAWS / API)**?
   Če ne, potrebujete licenco **Connector** (pri Datalabu ~179 € enkratno ali ~8,90 €/mesec + DDV, preverite pri partnerju) in namestitev pri partnerju.
4. Kdo je vaš Datalab partner? (ime, kontaktna oseba, e-pošta, telefon)
5. **Naslov API-ja** (npr. `https://pantheon.termogradnje.si:8443`) in ali je **dosegljiv z interneta** prek HTTPS.
   - Če NI dosegljiv z interneta: ali imate računalnik v podjetju, ki je vedno prižgan? (sinhronizacija lahko teče tam)
6. Ime **baze / podjetja** v PANTHEON-u, iz katere naj se berejo artikli.
7. Prosim ustvarite **ločenega uporabnika samo za splet** (npr. `splet`) z **dovoljenjem samo za branje artiklov** (in zalog, če jih želimo prikazati). Nikakor ne skrbniški račun.
   → uporabniško ime + geslo pošljite **ločeno** (ne v isti e-pošti), najbolje po telefonu/SMS.

## 2. Kateri artikli gredo na splet

8. Ali imate v PANTHEON-u že oznako, kateri artikli so za splet (polje »Splet«, klasifikacija, skupina, dodatno polje)?
   - Če ne: se strinjate, da partner doda polje **»Prikaži na spletu« (D/N)**, ki ga boste kljukali sami?
9. Ali so v šifrantu artikli, ki se **ne smejo** pokazati (storitve, embalaža, palete, interni artikli, ukinjeni artikli)? Kako jih ločimo?
10. Približno koliko artiklov bo na spletu? (10, 100, 1000+)

## 3. Kategorije na strani

11. Kako so artikli razvrščeni v PANTHEON-u (klasifikacija / skupina / podskupina)? Prosim za **seznam klasifikacij**.
12. Potrdite, katera PANTHEON klasifikacija spada v katero kategorijo na strani:
    Betoni · Opeke · Izolacijski materiali · Plošče in moduli · Malte in kiti · Tesnila in tkanine · Keramika · Prefabrikati · Peči in oprema · Cementi · Orodje
    (lahko so tudi drugačne — nove kategorije se na strani pojavijo same)

## 4. Podatki o artiklu — kaj imate in kje (v katerem polju)

Za vsako vrstico: **ali ta podatek imate v PANTHEON-u in v katerem polju?**

| Na spletu | Primer | Ali obstaja? Polje v PANTHEON-u |
|---|---|---|
| Šifra (ident) | TG-1400 | |
| Naziv | Ognjevzdržni beton TG-1400 | |
| Opis za kupce | 1–3 stavki | |
| Klasifikacija / skupina | BETONI | |
| Merska enota / pakiranje | vreča 25 kg | |
| Maks. delovna temperatura | 1400 °C | |
| Tehnični podatek (gostota ipd.) | 2.200 kg/m³ | |
| Zaloga | 120 | |
| Prodajna cena (brez DDV) | 38,50 € | |
| Slika | | |
| Tehnični list (PDF) | | |

13. Ali so **opisi** v PANTHEON-u primerni za kupce, ali so interni (kratice, opombe)? Če niso, jih lahko dopolnimo ročno za splet.
14. Ali so **slike** shranjene v PANTHEON-u pri artiklu? Če ne — kje so (mapa, strežnik)? Kdo jih bo poslal?
15. Ali imate **tehnične liste (PDF)** in varnostne liste? Kje so shranjeni in kako so poimenovani (po šifri?)

## 5. Kaj prikazati kupcem

16. Ali naj bodo **cene** vidne na spletu, ali povsod »po ponudbi«? Če da: kateri cenik (redni, B2B)?
17. Ali naj se prikaže **zaloga**? Samo »Na zalogi / Po naročilu« ali tudi količina? Iz katerega skladišča?
18. Kateri artikli so **lastna proizvodnja** (dobijo oznako »Lastna proizvodnja«)?

## 6. Posodabljanje

19. Kako pogosto naj se stran posodobi? (predlog: **vsako noč** + ročni gumb »Posodobi zdaj«)
20. Kdo pri vas bo urejal artikle za splet v PANTHEON-u in komu javim, če sinhronizacija ne uspe? (ime, e-pošta)
21. Ali lahko za test dobim **izvoz šifranta artiklov** (Excel/CSV) že zdaj — da pripravim kategorije, preden je API odprt?

---

### Kaj mi mora stranka/partner na koncu poslati

- [ ] naslov API-ja (URL) in ime baze
- [ ] uporabniško ime + geslo za uporabnika »splet« (ločeno, varno)
- [ ] potrditev, da je API dosegljiv z interneta (ali računalnik v podjetju za sinhronizacijo)
- [ ] ime polja za »prikaži na spletu«
- [ ] seznam klasifikacij → kategorije na strani
- [ ] imena polj za: opis, enoto, temperaturo, tehnični podatek, zalogo, ceno, sliko, PDF
- [ ] odločitev: cene DA/NE, zaloga DA/NE
- [ ] testni izvoz artiklov (CSV/Excel)
- [ ] kontakt Datalab partnerja
