# Xammar Arcade

Portal de minijocs didàctics de l'Institut Eugeni Xammar.

## Objectiu

Presentar la iniciativa i facilitar l'accés directe a les pàgines dels subprojectes. No concentra els jocs, les dades o l'administració: cada subprojecte conserva el seu propi repositori, contingut i identitat visual.

- Science Arcade: [web pública](https://irenep-xammar.github.io/-fisica-quimica-3eso/).
- L'Art en joc! i Music Master: propostes encara sense enllaç públic confirmat.

## Desenvolupament

Web estàtica HTML i CSS, sense registre, serveis externs ni JavaScript necessari. Per revisar-la, descarregueu el repositori o la branca de desenvolupament i obriu `index.html` al navegador. No cal instal·lar res.

Per incorporar un subprojecte, afegiu o actualitzeu la seva targeta a `index.html` amb el nom, la disciplina, una descripció curta i l'URL de la versió publicada comprovada. Mentre no hi hagi URL confirmada, manteniu-la sense enllaç actiu. Si es transfereix un subprojecte, actualitzeu la seva adreça. Si es transfereix el portal, comproveu la nova adreça pública.

La branca `develop` és el lloc de desenvolupament; `main` només conté la versió autoritzada per publicar. Un cop validat el portal i autoritzada la publicació, configureu GitHub Pages perquè desplegui des de `main`, carpeta `/(root)`.

## Recursos visuals

Imatge de portada original generada per al projecte amb ImageGen, a `assets/aprenentatge-en-joc.webp`. Representa aprenentatge lúdic amb objectes de diferents disciplines; és una il·lustració ambiental, no un diagrama científic. El logotip tipogràfic i la paleta proposats són provisionals fins que la persona responsable els validi.

## Comprovacions

`python tests/portal-smoke.py` verifica l'HTML, els recursos locals i la selecció d'enllaços. Cal fer una revisió real al navegador abans de publicar.
