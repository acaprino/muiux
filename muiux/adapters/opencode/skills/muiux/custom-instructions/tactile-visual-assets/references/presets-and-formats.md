# Formati e abbinamenti materici

Scheda di lavoro ricostruita per MUIUX dai passi 1–5 e dalle avvertenze del testo fornito. Le frasi di esempio sono nuove. Per le istruzioni complete apri `../SKILL.source.md` nel pacchetto esportato.

## Formati

Sostituisci i campi con dati del brief. Prevalgono le misure e i ritagli richiesti dal canale di destinazione.

| Destinazione | Impostazione e prova |
| --- | --- |
| Hero o sfondo | 16:9 o 21:9. Per un titolo a sinistra tieni il meccanismo nei due terzi destri. Salva il punto focale e il rettangolo libero per H1 e CTA HTML. Prova il ritaglio verticale. Se serve cambia l'inquadratura mobile. |
| Bento o feature | 1:1, 4:3 o 3:2. Un solo fenomeno leggibile anche in miniatura. Cambia scala o dettaglio per ogni funzione. Conserva fondo, palette, luce e finitura. |
| PNG scontornato | 1:1. Usa la trasparenza reale del generatore. Verifica il canale alfa e i bordi su due fondi, chiaro e scuro. Una scacchiera stampata nell'immagine va scartata. |
| Poster, copertina, slide o OG | 3:4, 2:3 o 16:9 secondo il supporto. Composizione frontale al vivo. Per stampa rispetta dimensioni e abbondanza richieste. Se il titolo è parte del visual usa 1–3 parole e una riga di metadati forniti fra filetti sottili. Per una cover senza testo lascia spazio alla tipografia esterna. |
| Badge, divisore o altro | Adatta rapporto e margini al contenitore reale. Un riflesso locale o un filo metallico deve rimanere leggibile alla misura finale. |
| Loop o componente | Fissa dimensioni, stato iniziale, evento o periodo, punto di raccordo e fotogramma statico. Per un loop periodico usa la fase t/T su [0,1), evitando un doppio fotogramma alla giunzione. Il movimento deve spiegare la materia. |

## Matrice aperta

| Mondo originale | Contrasto su base opaca | Moto possibile |
| --- | --- | --- |
| Incisione botanica, anatomica o mappa d'archivio | Foglia di rame, oro o ottone sulla carta | Riflesso che percorre una vena |
| Scheda Jacquard, griglia o inchiostro sumi-e | Vetro cannettato satinato su matrice opaca | Lastra che scorre e mette a fuoco un solo percorso |
| Cyber-anime anni Novanta, chassis neurale o tavola CAD | Cromo liquido, fibra ciano e nodo rosso | Impulso nel cavo, battito al nodo o lenta rotazione di un anello |
| Neo-noir urbano, ziggurat nella nebbia | Vetro rigato bagnato e fascio diagnostico | Pioggia lenta, luce volumetrica o scansione sul nucleo |
| Meccanica vittoriana, calcolatrice a ingranaggi | Ottone goffrato e lente sul rubino | Rotazione cadenzata, fuoco della lente o luce calda nelle valvole |
| Laboratorio orbitale in ceramica e titanio | Prisma olografico e raggio dorato | Cristallo sospeso o rotazione della rete ottica |
| Fotoelasticità, specchio segmentato o camera scientifica | Lamina iridescente o specchio selettivo | Frange di stress o riflessione variabile con l'incidenza |

Per una serie mantieni l'abbinamento. Per esplorare alternative cambia anche mondo, scala e logica del gesto. Prova ad esempio cartografia abissale e resina ambrata oppure un disegno anatomico con un anello ai fosfori. La finitura occupa il 15–35% del campo visivo. Traduci le citazioni culturali in oggetti, scene e figure originali.

## Composizione dei prompt

Per poster e card piatte inizia con `flat front-facing full-bleed graphic that fills the whole frame to the edges, no frame, no borders, no mockup, no drop shadows.`

Per gli scontorni usa `isolated on a pure transparent background, centered, clean crisp edges, no cast shadow clipping at frame borders.`

Inserisci soggetto, relazione con il prodotto, base opaca, area della finitura, luce, formato e zona protetta. Esempio per il filtraggio degli eventi in una hero 21:9 con copy a sinistra

> On matte indigo paper, a Jacquard grid dissolves into irregular ink dots. On the right a narrow satin fluted-glass lens aligns just one trace. Keep the left third quiet, flat and dark. Restrained cyan edge light. Front view, panoramic 21:9.

Concludi hero, bento, scontorni e altri asset senza testo con `Do not render any text, letters, numbers, logos, or UI chrome.`

Per la grafica con testo autorizzato elenca le stringhe esatte fra virgolette e chiudi con `Render only the text listed above. Do not add any other words, names, dates, times, locations, contact details, or placeholder fields.` Verifica la resa dei glifi. Se necessario componi il testo in un livello tipografico separato.

## Da un'immagine a un effetto

Nell'esempio Jacquard salva la base inchiostro, la maschera della lente e lo stato fermo già leggibile. Una traslazione semplice può usare SVG e CSS. Se serve rifrangere la trama in tempo reale, passa a `shader-effects` la base senza vetro, la maschera, la zona libera e l'asse del gesto. Applica la rifrazione una sola volta. In assenza di GPU o con movimento ridotto mostra lo stato fermo. Nessuna etichetta o azione essenziale dipende dal movimento.
