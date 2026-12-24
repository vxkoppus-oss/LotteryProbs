import sys
p=sys.argv[1];s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
sub('<nav id="games">','<p><select id="country" aria-label="Country"><option value="fr">France</option><option value="it">Italia</option></select> <select id="lang" aria-label="Language"><option value="0">English</option><option value="1">Français</option><option value="2">Español</option><option value="3">Italiano</option><option value="4">Deutsch</option></select></p><nav id="games">')
sub('<h1>French lottery odds</h1>','<h1>Lottery odds</h1>')
sub('18+. Gambling involves risks. Help: Joueurs Info Service, 09 74 75 13 13. Not affiliated with FDJ. Game formats checked December 2026.','18+. Gambling involves risks. <span id="help"></span> Not affiliated with any lottery operator. Game formats checked December 2026.')
sub("let id='loto'",r'''const wfl=[];for(let i=10;i>=0;i--)wfl.push(i+'+1',i+'+0');
Object.assign(G,{se:{n:'SuperEnalotto',N:90,k:6,d:6,w:4,r:['6','5+J','5','4','3','2']},md:{n:'MillionDay',N:55,k:5,d:5,w:14},ej:{n:'EuroJackpot',N:50,k:5,d:5,B:12,b:2,bn:'Euro',w:2,r:G.em.r.slice(0,-1)},
vc:{n:'VinciCasa',N:40,k:5,d:5,w:7},wl:{n:'Win for Life Classico',N:20,k:10,d:10,B:20,b:1,bn:'Numerone',r:wfl},lo:{n:'Lotto',N:90,k:5,d:5,w:4},tl:{n:'10eLotto',N:90,k:10,d:20}});
const IT=['se','md','ej','vc','wl','lo','tl'],PICK={keno:[4,10],lo:[1,5],tl:[1,10]};
Object.assign(M,{se:['Not fixed (2 numbers)','Jackpot, varies'],md:['Not confirmed here','1,000,000 €'],ej:['Not confirmed here','Jackpot, up to 120 million €'],vc:['Not fixed (2 numbers)','500,000 € (cash and home)'],wl:['Not confirmed here','3,000 € a month for 20 years'],lo:['Depends on bet and stake','Depends on bet and stake'],tl:['Depends on numbers played','Depends on options']});
let id='loto' ''')
sub(" return g.r.map(s=>{const[m,j]"," return g.r.map(s=>{if(s==='5+J')return['5 + Jolly',pm(5)/84,d=>hits(main,d.m)===5&&main.includes(d.b[0])];if(id==='se'&&s==='5')return[s,pm(5)*83/84,d=>hits(main,d.m)===5&&!main.includes(d.b[0])];const[m,j]")
a=s.index("$('rules').textContent=R[id]");b=s.index("$('jack')",a)
s=s[:a]+'''$('rules').textContent=R[id]?R[id]+'\\nCost: '+{loto:'2.20 € per grid',sl:'3 € per grid',gl:'5 € per grid',em:'2.50 € per grid',ed:'2.50 € per grid',keno:'from 1 €',cr:'1 € per grid, per draw',am:'from 2 € per draw'}[id]+'.':'Pick '+g.k+' numbers from 1–'+g.N+(g.B?' and '+g.b+' from 1–'+g.B:'')+'; '+g.d+' are drawn.'+(id==='lo'?' Choose one city wheel (ruota).':'')+'\\nCost: '+{se:'1 €',md:'1 €',ej:'2 €',vc:'2 €',wl:'1 € or 2 €',lo:'from 1 €',tl:'from 1 €'}[id]+'.';\n '''+s[b:]
sub(" $('check').textContent=t;"," $('check').textContent=t;setTimeout(tr);")
sub("[...$('games').children].forEach(","[...$('games').children].forEach(b=>b.hidden=IT.includes(b.dataset.g)!==IT.includes(x));[...$('games').children].forEach(")
sub("$('kenoK').innerHTML=x==='keno'?","$('help').textContent=IT.includes(x)?'Help: Telefono Verde 800 558822.':'Help: Joueurs Info Service, 09 74 75 13 13.';\n $('kenoK').innerHTML=PICK[x]?")
sub("[4,5,6,7,8,9,10].map(v=>`<option${v===10?' selected':''}>","Array.from({length:PICK[x]?PICK[x][1]-PICK[x][0]+1:0},(_,i)=>i+PICK[x][0]).map(v=>`<option${v===g.k?' selected':''}>")
sub("if(x==='keno')$('sel')","if(PICK[x])$('sel')")
sub(r"col(/^boule_?\d+$/)",r"col(/^(boule_?|n|numero_?)\d+$/)")
sub(r"col(/^(numero_chance|etoile_\d|numero_dream)$/)",r"col(/^(numero_chance|etoile_\d|numero_dream|jolly|numerone|euro_?\d)$/)")
sub("[1,4,9,16,25,36,49]","[1,4,9,16,25,36,49,64,81]")
sub("41,43,47,53])","41,43,47,53,59,61,67,71,73,79,83,89])")
sub("[1,2,3,5,8,13,21,34,55])","[1,2,3,5,8,13,21,34,55,89])")
T='''Chance of the top prize, one grid|Chance du gros lot, une grille|Probabilidad del premio mayor, un boleto|Probabilità del primo premio, una giocata|Chance auf den Hauptgewinn, ein Tipp
Lottery odds|Probabilités loterie|Probabilidades de lotería|Probabilità lotterie|Lotto-Chancen
Rules|Règles|Reglas|Regole|Regeln
Odds and incidence|Probabilités et fréquences|Probabilidades y frecuencias|Probabilità e frequenze|Chancen und Häufigkeiten
Match|Bons numéros|Aciertos|Indovinati|Treffer
Odds|Chances|Probabilidad|Probabilità|Chance
Rate|Taux|Tasa|Tasso|Quote
Past|Passé|Pasado|Passato|Bisher
Add-ons|Options|Opciones|Opzioni|Zusatzspiele
Your grid|Votre grille|Tu boleto|La tua giocata|Dein Tipp
Clear grid|Effacer|Borrar|Cancella|Löschen
Patterns to discard|Motifs à écarter|Patrones a descartar|Schemi da escludere|Muster ausschließen
Combinations discarded|Combinaisons écartées|Combinaciones descartadas|Combinazioni escluse|Ausgeschlossene Kombinationen
Combinations left|Combinaisons restantes|Combinaciones restantes|Combinazioni rimaste|Verbleibende Kombinationen
Select all|Tout sélectionner|Seleccionar todo|Seleziona tutto|Alle auswählen
Pattern|Motif|Patrón|Schema|Muster
Past top-prize draws|Tirages passés au gros lot|Sorteos pasados (premio mayor)|Estrazioni passate (primo premio)|Frühere Ziehungen (Hauptgewinn)
Generate 5 grids|Générer 5 grilles|Generar 5 boletos|Genera 5 giocate|5 Tipps erzeugen
Past draws|Tirages passés|Sorteos pasados|Estrazioni passate|Frühere Ziehungen
Number|Numéro|Número|Numero|Zahl
Seen in|Sorti dans|Salió en|Uscito in|Gezogen in
Expected|Attendu|Esperado|Atteso|Erwartet
3+ consecutive numbers|3+ numéros consécutifs|3+ números consecutivos|3+ numeri consecutivi|3+ Zahlen in Folge
Fixed step (5, 10, 15…)|Pas constant|Paso fijo|Passo fisso|Fester Abstand
Multiples of one number (3 or more)|Multiples d’un même nombre|Múltiplos de un número|Multipli di un numero|Vielfache einer Zahl
Doubling (1, 2, 4, 8…)|Doublement|Duplicación|Raddoppio|Verdopplung
All squares|Que des carrés|Solo cuadrados|Solo quadrati|Nur Quadratzahlen
All primes|Que des premiers|Solo primos|Solo primi|Nur Primzahlen
All Fibonacci|Que Fibonacci|Solo Fibonacci|Solo Fibonacci|Nur Fibonacci
Only 1–31 (birthdays, ages)|Que 1–31 (anniversaires)|Solo 1–31 (cumpleaños)|Solo 1–31 (compleanni)|Nur 1–31 (Geburtstage)
Only 1–12 (months)|Que 1–12 (mois)|Solo 1–12 (meses)|Solo 1–12 (mesi)|Nur 1–12 (Monate)
Year-like: has 19, or 20 with one up to 26|Type année (19 ou 20)|Tipo año (19 o 20)|Tipo anno (19 o 20)|Jahreszahl (19 oder 20)
One row or column on the slip|Une ligne ou colonne|Una fila o columna|Una riga o colonna|Eine Zeile oder Spalte
One diagonal|Une diagonale|Una diagonal|Una diagonale|Eine Diagonale
Cross, L or T shape|Croix, L ou T|Cruz, L o T|Croce, L o T|Kreuz, L oder T
Includes the four corners|Les quatre coins|Las cuatro esquinas|I quattro angoli|Alle vier Ecken
Last draw repeated|Dernier tirage répété|Último sorteo repetido|Ultima estrazione ripetuta|Letzte Ziehung wiederholt
Last draw shifted by ±1|Dernier tirage ±1|Último sorteo ±1|Ultima estrazione ±1|Letzte Ziehung ±1
Mirror of the last draw|Miroir du dernier tirage|Espejo del último sorteo|Specchio dell’ultima|Spiegel der letzten Ziehung
Only the 10 most drawn numbers|Les 10 plus sortis|Los 10 más frecuentes|I 10 più frequenti|Die 10 häufigsten
Only the 10 most overdue numbers|Les 10 plus en retard|Los 10 más atrasados|I 10 più ritardatari|Die 10 überfälligsten
A previous winning combination|Combinaison déjà tirée|Combinación ya premiada|Combinazione già uscita|Schon gezogene Kombination
3+ with the same last digit|3+ même dernier chiffre|3+ con igual terminación|3+ stessa cifra finale|3+ gleiche Endziffer
Reversed pair (12 and 21)|Paire inversée|Par invertido|Coppia invertita|Spiegelzahlen
All odd or all even|Tous pairs ou impairs|Todos pares o impares|Tutti pari o dispari|Nur gerade oder ungerade
All low or all high|Tous petits ou grands|Todos bajos o altos|Tutti bassi o alti|Nur niedrig oder hoch
One group of ten|Une seule dizaine|Una sola decena|Una sola decina|Eine Zehnergruppe
Well spread (each in its own group of ten)|Bien répartis|Bien repartidos|Ben distribuiti|Gut verteilt
Contains both 7 and 13|Contient 7 et 13|Contiene 7 y 13|Contiene 7 e 13|Enthält 7 und 13
TV sequence: 4+ of 4 8 15 16 23 42|Série télé|Secuencia de TV|Sequenza TV|TV-Zahlenfolge'''
sub("function game(x){",'''const T={};`'''+T+'''`.split('\\n').forEach(l=>{const a=l.split('|');T[a[0]]=a});
function tr(){const L=+$('lang').value;document.documentElement.lang=['en','fr','es','it','de'][L];const w=document.createTreeWalker(document.body,4);let n;while(n=w.nextNode()){const e=n.en||n.nodeValue,a=T[e.trim()];if(a){n.en=e;const v=e.replace(e.trim(),a[L]);if(n.nodeValue!==v)n.nodeValue=v}}}
function game(x){''')
sub("game('loto');\n","$('lang').onchange=tr;$('country').onchange=e=>game(e.target.value==='it'?'se':'loto');\ngame('loto');\n")
if "const t=document.createElement('span');" in s: pass
sub("sl:'#7c3aed',","sl:'#7c3aed',se:'#166534',md:'#854d0e',ej:'#9f1239',vc:'#155e75',wl:'#5b21b6',lo:'#334155',tl:'#9a3412',")
open(p,'w').write(s)
