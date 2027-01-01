# Strumenti di Melting Post
Ramo di servizio: genera le pagine del ramo `main`, che è il sito pubblico.
`node pubblica.js <cartella main> articoli.txt diario.txt registri.txt pagine.txt`
`node put.js prezzi.txt` calcola il conto finto delle put prudenti.

Se stampa "NON PUBBLICARE" non si fa nessun commit.

`pubblica.js` crea anche `img/a/<id>.jpg`, l'immagine di condivisione di ogni articolo (script `anteprime.py`): i file nuovi in `img/a` sono previsti e vanno pubblicati.

Testata: sul telefono il menu è chiuso dietro il pulsante "Menu" (stile.css, classe .menu). `pubblica.js` copia la stessa testata in gioco e lavoro.

`video_ab/`: domande, script dei video "A o B?" (v.py) e della pagina gioco (gioco.py).

`en.json` e `en.js`: sezione inglese `/en/`. Per aggiungere un articolo inglese basta aggiungerlo a `en.json` (campo `it` = id dell'articolo italiano).
