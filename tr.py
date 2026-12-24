import sys,json
p=sys.argv[1];s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
ST='''“Past” is the share of imported draws your grid would have matched.|« Passé » : part des tirages importés que votre grille aurait trouvés.|«Pasado»: parte de los sorteos importados que tu boleto habría acertado.|«Passato»: quota delle estrazioni importate che la giocata avrebbe centrato.|„Bisher“: Anteil der importierten Ziehungen, die dein Tipp getroffen hätte.
Discarding patterns does not improve your odds: every grid is equally likely. It can lower the chance of sharing a prize.|Écarter des motifs n’améliore pas vos chances : toutes les grilles sont équiprobables. Cela peut réduire le risque de partager un gain.|Descartar patrones no mejora tus probabilidades: todos los boletos son igual de probables. Puede reducir el riesgo de compartir premio.|Escludere schemi non migliora le probabilità: tutte le giocate sono equiprobabili. Può ridurre il rischio di dividere il premio.|Muster auszuschließen erhöht die Chancen nicht: Jeder Tipp ist gleich wahrscheinlich. Es kann das Teilen eines Gewinns seltener machen.
Counts are past draws whose main numbers fit the pattern (bonus numbers ignored). They need imported draws and are not shown for Keno or Amigo. Slip shapes use the 7-column grid above.|Nombre de tirages passés dont les numéros principaux suivent le motif (hors bonus). Nécessite des tirages importés ; non affiché pour Keno et Amigo. Formes sur la grille à 7 colonnes.|Sorteos pasados cuyos números principales siguen el patrón (sin extras). Requiere sorteos importados; no se muestra en Keno ni Amigo. Formas sobre la cuadrícula de 7 columnas.|Estrazioni passate i cui numeri principali seguono lo schema (senza extra). Servono estrazioni importate; non mostrato per Keno e Amigo. Forme sulla griglia a 7 colonne.|Frühere Ziehungen, deren Hauptzahlen zum Muster passen (ohne Zusatzzahlen). Benötigt importierte Ziehungen; nicht für Keno und Amigo. Formen im 7-spaltigen Raster.
Grids that matched at least|Grilles ayant trouvé au moins|Boletos que acertaron al menos|Giocate con almeno|Tipps mit mindestens
numbers more than|numéros plus de|números más de|numeri più di|Treffern, öfter als
times|fois|veces|volte|mal
18+. Gambling involves risks.|18+. Les jeux d’argent comportent des risques.|+18. El juego conlleva riesgos.|18+. Il gioco comporta rischi.|Ab 18. Glücksspiel birgt Risiken.
Not affiliated with any lottery operator. Game formats checked December 2026.|Sans lien avec un opérateur. Formats vérifiés en décembre 2026.|Sin relación con ningún operador. Formatos revisados en diciembre de 2026.|Non affiliato ad alcun operatore. Formati verificati a dicembre 2026.|Mit keinem Anbieter verbunden. Stand Dezember 2026.
Numbers played|Numéros joués|Números jugados|Numeri giocati|Gespielte Zahlen
Game|Jeu|Juego|Gioco|Spiel
What is known|Informations|Información|Informazioni|Bekannte Angaben
Up to 500,000 €; minimum not confirmed|Jusqu’à 500 000 € ; minimum non confirmé|Hasta 500 000 €; mínimo sin confirmar|Fino a 500.000 €; minimo non confermato|Bis 500.000 €; Minimum unbestätigt
About 1 in 4 to win; minimum not confirmed|Environ 1 chance sur 4 ; minimum non confirmé|Aprox. 1 de cada 4; mínimo sin confirmar|Circa 1 su 4; minimo non confermato|Etwa 1 zu 4; Minimum unbestätigt'''
sub("`.split('\\n').forEach","\n"+ST+"`.split('\\n').forEach")
# past-draw paragraphs (either version)
import re
m=re.search(r'<h2>Past draws</h2><p>(.*?)</p>',s); txt=m.group(1)
auto=txt.startswith('Loto,')
X=[txt]+(['Loto, EuroMillions et EuroDreams se chargent seuls. Pour les autres jeux, importez un CSV.','Loto, EuroMillions y EuroDreams se cargan solos. Para los demás, importa un CSV.','Loto, EuroMillions ed EuroDreams si caricano da soli. Per gli altri, importa un CSV.','Loto, EuroMillions und EuroDreams laden automatisch. Sonst CSV importieren.'] if auto else ['Téléchargez l’historique chez l’opérateur, décompressez-le, puis importez le CSV.','Descarga el historial del operador, descomprímelo e importa el CSV.','Scarica lo storico dall’operatore, estrailo e importa il CSV.','Historie beim Anbieter laden, entpacken und die CSV importieren.'])
sub("`.split('\\n').forEach","\n"+'|'.join(X)+"`.split('\\n').forEach")
RX=r'''const P=[
[/1 in (?=\d)/g,'1 sur ','1 entre ','1 su ','1 zu '],
[/Smallest prize: /,'Plus petit gain : ','Premio mínimo: ','Premio minimo: ','Kleinster Gewinn: '],
[/Top prize starts at: /,'Gros lot à partir de : ','Premio mayor desde: ','Primo premio da: ','Hauptgewinn ab: '],
[/Not fixed|Varies/,'Variable','Variable','Variabile','Variabel'],
[/Not confirmed here/,'Non confirmé','Sin confirmar','Non confermato','Unbestätigt'],
[/Depends on [^\n]*/,'Selon la mise et les numéros','Según apuesta y números','Dipende da puntata e numeri','Je nach Einsatz und Zahlen'],
[/a month for (\d+) years/,'par mois pendant $1 ans','al mes durante $1 años','al mese per $1 anni','monatlich, $1 Jahre lang'],
[/million/,'millions','millones','milioni','Mio.'],
[/\(Chance number only\)/,'(numéro Chance seul)','(solo número Chance)','(solo numero Chance)','(nur Chance-Zahl)'],
[/\((\d) numbers\)/,'($1 numéros)','($1 números)','($1 numeri)','($1 Zahlen)'],
[/(\d+) numbers$/,'$1 numéros','$1 números','$1 numeri','$1 Zahlen'],
[/One grid per draw: on average once every (.*) years \((\d+) draws a week\)\./,'Une grille par tirage : en moyenne une fois tous les $1 ans ($2 tirages par semaine).','Un boleto por sorteo: de media una vez cada $1 años ($2 sorteos por semana).','Una giocata a estrazione: in media una volta ogni $1 anni ($2 estrazioni a settimana).','Ein Tipp pro Ziehung: im Schnitt alle $1 Jahre ($2 Ziehungen pro Woche).'],
[/^Pick (\d+) numbers from 1–(\d+)\.$/m,'Choisissez $1 numéros de 1 à $2.','Elige $1 números del 1 al $2.','Scegli $1 numeri da 1 a $2.','Wähle $1 Zahlen von 1–$2.'],
[/^Bonus: (\d+) from 1–(\d+)\.$/m,'Bonus : $1 de 1 à $2.','Extra: $1 del 1 al $2.','Extra: $1 da 1 a $2.','Zusatz: $1 von 1–$2.'],
[/^Numbers drawn: (\d+)\.$/m,'Numéros tirés : $1.','Números sorteados: $1.','Numeri estratti: $1.','Gezogene Zahlen: $1.'],
[/Draw days: /,'Jours de tirage : ','Días de sorteo: ','Giorni di estrazione: ','Ziehungstage: '],
[/Cost: /,'Prix : ','Precio: ','Costo: ','Preis: '],
[/from (?=\d)/,'dès ','desde ','da ','ab '],
[/per grid, per draw/,'par grille et tirage','por boleto y sorteo','a giocata per estrazione','pro Tipp und Ziehung'],
[/per grid/,'par grille','por boleto','a giocata','pro Tipp'],
[/per draw/,'par tirage','por sorteo','a estrazione','pro Ziehung'],
[/ or (?=\d)/,' ou ',' o ',' o ',' oder '],
[/Pick (\d+) numbers(, then (\d+) (\w+))?\./,'Choisissez $1 numéros. Bonus : $3 $4','Elige $1 números. Extra: $3 $4','Scegli $1 numeri. Extra: $3 $4','Wähle $1 Zahlen. Zusatz: $3 $4'],
[/No listed pattern\./,'Aucun motif repéré.','Ningún patrón.','Nessuno schema.','Kein Muster.'],
[/Patterns: /,'Motifs : ','Patrones: ','Schemi: ','Muster: '],
[/Past results in (\d+) draws: /,'Résultats sur $1 tirages : ','Resultados en $1 sorteos: ','Risultati su $1 estrazioni: ','Ergebnisse aus $1 Ziehungen: '],
[/Prize rules vary, so not every match paid\./,'Selon le jeu, tout résultat n’est pas gagnant.','No todos los aciertos tienen premio.','Non tutti i risultati vincono.','Nicht jeder Treffer gewinnt.'],
[/Import past draws to see how often it has come up\./,'Importez des tirages pour voir sa fréquence.','Importa sorteos para ver su frecuencia.','Importa estrazioni per vederne la frequenza.','Importiere Ziehungen für die Häufigkeit.'],
[/No draws loaded for /,'Aucun tirage chargé : ','Sin sorteos cargados: ','Nessuna estrazione caricata: ','Keine Ziehungen geladen: '],
[/(\d+) draws loaded for /,'$1 tirages chargés : ','$1 sorteos cargados: ','$1 estrazioni caricate: ','$1 Ziehungen geladen: '],
[/Draws updated on /,'Mis à jour le ','Actualizado el ','Aggiornato il ','Aktualisiert am '],
[/No grid passes\. Loosen a filter\./,'Aucune grille possible. Assouplissez un filtre.','Ningún boleto pasa. Relaja un filtro.','Nessuna giocata valida. Allenta un filtro.','Kein Tipp möglich. Filter lockern.'],
[/The past-wins filter needs imported draws\./,'Ce filtre nécessite des tirages importés.','Este filtro requiere sorteos importados.','Il filtro richiede estrazioni importate.','Dieser Filter braucht importierte Ziehungen.'],
[/Counting…/,'Calcul…','Calculando…','Calcolo…','Berechnung…'],
[/file\(s\) didn’t match this game’s columns\./,'fichier(s) avec des colonnes incompatibles.','archivo(s) con columnas no válidas.','file con colonne non valide.','Datei(en) mit falschen Spalten.'],
[/Help: /,'Aide : ','Ayuda: ','Aiuto: ','Hilfe: ']];
const DAYS={loto:[1,3,6],em:[2,5],ed:[1,4],ej:[2,5],se:[2,4,5,6],cr:[6]};
'''
sub("function tr(){",RX+"function tr(){")
sub("const e=n.en||n.nodeValue,a=T[e.trim()];if(a){n.en=e;const v=e.replace(e.trim(),a[L]);if(n.nodeValue!==v)n.nodeValue=v}",
"const e=n.en??n.nodeValue,a=T[e.trim()];n.en=e;let v=e;if(L){if(a)v=e.replace(e.trim(),a[L]);else{for(const q of P)v=v.replace(q[0],q[L]);if(n.parentNode&&n.parentNode.id==='check')for(const k in F){const t=T[F[k][0]];if(t)v=v.replace(F[k][0],t[L])}}}if(n.nodeValue!==v)n.nodeValue=v")
sub("$('rules').textContent=R[id]?","const L=+$('lang').value,en=['fr','es','it','de'];\n $('rules').textContent=R[id]&&!L?")
sub("'Pick '+g.k+' numbers from 1–'+g.N+(g.B?' and '+g.b+' from 1–'+g.B:'')+'; '+g.d+' are drawn.'+(id==='lo'?' Choose one city wheel (ruota).':'')",
"'Pick '+g.k+' numbers from 1–'+g.N+'.'+(g.B?'\\nBonus: '+g.b+' from 1–'+g.B+'.':'')+'\\nNumbers drawn: '+g.d+'.'+(DAYS[id]?'\\nDraw days: '+DAYS[id].map(d=>new Intl.DateTimeFormat(L?en[L-1]:'en',{weekday:'long',timeZone:'UTC'}).format(Date.UTC(2023,0,1+d))).join(', ')+'.':'')+(id==='lo'?' (ruota)':'')")
sub(";setTimeout(tr);","; ")
sub("$('lang').onchange=tr;","$('lang').onchange=()=>{draw();tr()};new MutationObserver(tr).observe(document.body,{childList:true,subtree:true});")
open(p,'w').write(s)
