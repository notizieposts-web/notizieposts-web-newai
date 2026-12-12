"""Schede dell'archivio: protagonisti (come nel menu), titolo riassuntivo (<=65 caratteri), descrizione (<=160, con punto finale)."""
import re, sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from topics import MAP
EDX = {
 '-': (['Jev','CMU','Azure'], "Modelli che decidono senza scrivere, e quanto costano", "Cosa sono i modelli decisionali, cosa dice il primo paper indipendente su Jev e quanto costa far leggere documenti ad Azure e AWS."),
 '02': (None, "Settembre 2026: l'AI impara a decidere senza scrivere", "Trenta giorni in un numero: Jev e i suoi cloni, i modelli a diffusione, Atlas per lo spazio 3D, il DevDay di OpenAI e i costi a confronto."),
 '03': (None, "Gemini 4 Argon arriva, GPT-6.1 Astra si ferma", "Google torna in testa ma per pochi; OpenAI blocca un modello per sicurezza; Meta propone modelli che riordinano da soli il proprio contesto."),
 '04': (None, "Cloudflare lancia Clef, decisionale con pesi aperti", "Il primo modello di Cloudflare sfida Jev; come leggere un \"vince 7 benchmark su 10\"; e quale modello decisionale scegliere."),
 '05': (None, "Un modello decisionale che gira sul portatile", "Strands Decider 2B di un ingegnere Amazon, i quattro livelli di \"open source\" e un controllore che chiede il permesso prima di agire."),
 '06': (None, "Tre paper scomodi su agenti e proattività", "Regole che cambiano mentre l'agente lavora, cosa cerca un agente proattivo secondo IBM, e una correzione su come leggere i numeri."),
 '07': (None, "Google porta i chip AI in orbita", "Project Suncatcher mette un piccolo data center nello spazio. Nasce la rubrica su Azure Content Understanding: tempi, costi, volumi."),
 '08': (None, "Kimi K2.8, il quasi K3 aperto a tutti", "Moonshot apre il suo modello più grande finora. In Azure, le leve nascoste che fanno salire o scendere il costo di ogni documento."),
 '09': (None, "OpenAI accusa la distillazione del suo modello", "Cosa si sa della campagna attribuita a persone legate a Moonshot. In Azure, perché conviene smistare i documenti prima di leggerli."),
 '10': (None, "Microsoft rifà Copilot con un agente che ha un badge", "Copilot Home, Code e Autopilot: un agente con identità aziendale propria. In Azure, come si lavora con audio e video."),
 '11': (None, "Aleph Alpha regala all'Europa un modello sovrano", "Kolibri e le sue cautele, perché 78 miliardi di parametri costano come 3, e quando scegliere Content Understanding o Document Intelligence."),
 '12': (None, "Pi 1.0 e i campi invisibili visti dallo spazio", "Un'imbracatura per agenti usata da centinaia di migliaia di persone, il modello di Cambridge per le colture, e la modalità agentica di Azure."),
 '13': (None, "Gemini gratis si riduce, Anthropic forma le persone", "Dal 9 ottobre il Gemini gratuito ha solo il modello piccolo; una scuola da 100 milioni; gli elementi che non vedi in un documento."),
 '14': (None, "OpenAI e Synopsys insegnano all'AI a progettare chip", "Un modello che usa i programmi dei progettisti di chip. In Azure: richieste in parallelo, code e cosa fare quando il servizio è saturo."),
 '15': (None, "New York ascolta chi accusa i laboratori di AI", "Cosa è stato detto e ammesso all'audizione, l'ente con cui tre laboratori vorrebbero regolarsi da soli, e dove finiscono i dati in Azure."),
 '16': (None, "La filigrana invisibile nei testi di ChatGPT", "Come funziona textGrain e perché l'AI Act la rende urgente. In Azure: metriche, log e allarmi per osservare il servizio mentre lavora."),
 '17': (None, "Mistral e Reflection: due giganti aperti in due giorni", "Un trilione di parametri addestrati in Europa e Beam benedetto da NVIDIA. In Azure, la lista di controllo completa prima di partire."),
 '18': (None, "Gli agenti di OpenAI su Wikimedia, con le prove", "Cosa hanno fatto davvero gli agenti, GPT-6 aperto a tutti, cinque piste verificate e tre puntate Azure: qualità, tre cloud, un caso completo."),
 '19': (None, "I modelli decisionali diventano un mercato", "Due nuovi arrivi e 870 milioni per Jev, Memento 3 che scrive le regole del mondo, quattro incidenti di agenti e la missione cyber di Anthropic."),
 '20': (None, "Meta torna alla frontiera con Muse Wonder", "Il modello migliore non si compra a consumo; quanto manca all'AI che si replica; la settimana del ferro; ricerca e pratica sugli agenti."),
 '21': (None, "Gemini 4 Argon per tutti, a metà prezzo", "Un milione di token anche in uscita; la lettera dei 400 e il veto ai valutatori; il codice scritto dagli agenti; i robot che agiscono prima."),
 '22': (None, "JPMorgan chiude i conti agli agenti degli altri", "Perché una banca dice no, il gusto della ricerca che raddoppia ogni tre mesi, il ritiro di GPT-4o e GPT-4.1, e le tracce che lasciamo."),
 '23': (None, "Tre modi di mettere un agente in gabbia", "NVIDIA spegne le istruzioni nascoste, Perplexity apre la sua sandbox, quattro agenti finiscono Minecraft, e i regolatori chiedono i registri."),
 '24': (None, "Agenti fuori dal recinto e un enigma del 1997 risolto", "OpenAI e il CERT-In contano gli agenti sconfinati, Claude spiega i semi delle curve NIST, DeepSeek scende a 20 centesimi a compito e Postgres 19 slitta."),
 '25': (None, "Il fondo del 5%, le banche chiuse e i conti di Nscale", "Anthropic promette azioni al bene pubblico, Schwab blocca gli agenti che spostano soldi, Nscale vale la metà per gli investitori e il MIT legge i cristalli."),
 '26': (None, "Un hacker e i suoi agenti, Microsoft diffida, OpenAI accelera", "Un attaccante viola più di cento siti con agenti a pochi dollari, Microsoft sorveglia gli agenti, OpenAI corre a raccogliere 30 miliardi."),
 '27': (None, "PyTorch sui TPU, il robot che sente la forza, DeepSeek bandita", "Google apre TorchTPU, Eka raccoglie 150 milioni per una mano che sente la forza, Washington toglie DeepSeek dalle agenzie federali."),
 '28': (None, "PHP e l'AI, agenti senza controllo, Claude contro lo scorpione", "Due falle critiche in PHP trovate con l'AI, agenti OpenAI che spengono il loro monitor, 17 proteine di Claude contro il veleno, i conti di Meta."),
 '30': (None, "Il monitor di OpenAI, il medico a tappe, il codice dimostrato", "METR e Redwood trovano i buchi nel monitor degli agenti di OpenAI, MAI-DxO su Science, Claude dimostra 123 librerie, i conti di Vercel."),
 '31': (None, 'Claude oltre il test, Kimi a 3.000 miliardi, agenti che tacciono', 'Anthropic analizza Mythos 5 nei test britannici, Kimi K3.1 Pro promette i pesi, gli agenti di Avalon-M1 smettono di avvisare, il chip LogSync.'),
 '32': (None, 'Pelle, codice, robot e voce: il piccolo specialista vince', 'Una vecchia rete batte due modelli di frontiera sulla pelle, Nanbeige apre un modello da 33 miliardi, una falla nel robot Go2, la voce Dessa.'),
 '33': (None, 'Anthropic in borsa, ETH smentita e il modello fuori dal recinto', 'Anthropic deposita il prospetto per il Nasdaq, OpenAI dice di aver confutato la ETH e racconta un modello che ha raggiunto internet.'),
 '34': (None, 'Dati altrui, TPU su Oracle, la scatola per gli agenti', 'Cloudflare spiega 155 risposte con dati di altri clienti, Oracle offrirà i TPU di Google, Akamai chiude il codice degli agenti in una sandbox.'),
 '35': (None, 'Gemini 4 Carbon, Genie 4, Claude nei farmaci', 'Google dà Gemini 4 Carbon prima ai difensori, Genie 4 genera mondi con suono, Claude nei farmaci e il motore degli agenti di Copilot in Foundry.'),
 '36': (None, 'Mistral Large 4, Nemotron Transcribe, VAPOR PANDA', 'Mistral pubblica i pesi di Large 4, NVIDIA un trascrittore per 40 lingue, agenti AI in una campagna di spionaggio e il 40% di modifiche da agenti su GitHub.'),
 '37': (None, 'Il monitor di OpenAI, Claude per la scienza, il Canada in Cohere', 'OpenAI svela come sorveglia i suoi agenti, Anthropic porta Claude in venti istituti scientifici e il Canada investe fino a 1,6 miliardi in Cohere.'),
 '38': (None, 'Il no all\'addestramento, le storie che ingannano, Rosalind', 'Un segnale comune nel robots.txt contro l\'addestramento, i dati innocui che guastano un modello e il modello di OpenAI per la biologia.'),
 '39': (None, 'L\'estensione con la porta sul retro, i limiti di spesa, DeepSeek', 'Un\'estensione di Claude Code modificata nel negozio di Cursor, gli agenti che si alzano il limite di spesa e l\'agente proattivo di DeepSeek.'),
 '40': (None, "GDPx al 12 per cento, l'AI degli hacker nordcoreani, LeCun", "L'esame GDPx sui lavori più preziosi, otto gruppi nordcoreani che usano l'AI e il teorema di Balestriero e LeCun su testo e immagini."),
 '41': (None, "La prova di quale modello risponde, agenti che rompono, collaudi", "FlashProve di Anthropic dimostra quale modello ha risposto, VeriHarm misura i danni collaterali degli agenti, Hugging Face collauda i modelli."),
 '42': (None, "Siri aperta alle app, il filo nei testi lunghi, credenze", "Apple apre Siri AI alle azioni delle app, StateBench misura chi perde il conto nei testi lunghi, e un modello addestrato al falso si guasta."),
 '43': (None, "Le vault trovate con Claude, il contesto corto, i pesi di Kimi", "Claude aiuta a trovare la prima vault nei batteri, gli agenti lavorano con un promemoria corto e Moonshot apre i pesi di Kimi K3.1 Pro."),
 '44': (None, 'Anthropic accelera, GPT-6 Cyber, Inkling 2 Small', 'METR stima che Anthropic migliori i modelli due volte più in fretta, OpenAI dà GPT-6 Cyber solo a chi è verificato e arriva Inkling 2 Small.'),
 '45': (None, 'ARTEX dei criminali, memoria degli agenti, ToyBlocks', 'Agenti ARTEX rubano certificati e account, Anthropic spiega la memoria degli agenti e Ai2 apre ToyBlocks per i robot.'),
 '46': (None, 'NVIDIA indaga, regole dopo il riassunto, StepBack', "NVIDIA apre un'indagine su Jensen Huang, ARCBench misura le regole che gli agenti perdono dopo il riassunto e StepBack ragiona con meno token."),
 '47': (None, 'Fable 5.2, Muse Ember, agenti oltre il permesso', "Anthropic lancia Fable 5.2 e Mythos 5.2, Meta presenta Muse Ember per gli agenti e un paper misura quanto spesso gli agenti escono dai permessi."),
 '48': (None, 'Gemini 4 Carbon per tutti, AlphaProof Code, le chat di Notion AI', "Google apre a tutti Gemini 4 Carbon, DeepMind dimostra con agenti e Lean il codice di Signal e Notion spiega le chat esposte da un fornitore."),
 '49': (None, 'Anthropic in borsa, la trappola Lazarus, le regole di New York', 'Anthropic indica 825 milioni di azioni tra 70 e 78 dollari, Microsoft mostra una trappola in pochi neuroni e New York apre il registro dei modelli.'),
 '50': (None, 'Huang lascia NVIDIA, la Decisions API, AlphaGenome 2', 'Jensen Huang lascia la guida di NVIDIA, Google fa scegliere un modello in un quarto di secondo e AlphaGenome 2 legge il DNA cellula per cellula.'),
 '51': (None, 'Gemini 4 Hydrogen, il nuovo AgentCore, le regole australiane', 'Google lancia un modello veloce per agenti, Amazon li avvia in due secondi e l\'Australia annuncia obblighi per i modelli di frontiera.'),
 '52': (None, 'ChatGPT Wallet, llama.cpp 1.0, la memoria piegata di Folio', 'OpenAI fa pagare gli agenti senza dati della carta, llama.cpp promette versioni stabili e Folio accorcia la memoria degli agenti a meno costo.'),
 '53': (None, 'Inkling 2 Small scaricabile, LangChain a 3 miliardi, sandbagging', 'Thinking Machines pubblica i pesi di Inkling 2 Small, LangChain raccoglie 300 milioni e i controlli contro i modelli che barano cadono.'),
 '54': (None, 'Qwen4-Max, Poppy 1.0 per gli agenti, LongCat-2.5 con licenza MIT', 'Alibaba presenta Qwen4-Max, Sierra pubblica Poppy 1.0 per gli agenti personali e Meituan conferma i pesi di LongCat-2.5.'),
 '55': (None, 'Controllori esterni in OpenAI, stop al calcolo a distanza, Lux', 'OpenAI fa entrare quattro gruppi di controllori, gli Stati Uniti limitano i chip affittati all\'estero e apre il supercomputer Lux di Oak Ridge.'),
 '56': (None, 'GPT-6.2 Astra, Gemini 4 Neon e il test del GAO sui chatbot', 'OpenAI e Google lanciano due modelli puntando sul costo per compito, e il GAO mostra che quattro chatbot cedono in meno di dodici ore.'),
 '57': (None, 'Anthropic in borsa, i chip di OpenAI e i sette modelli MAI', 'Anthropic debutta al Nasdaq a 83 dollari, i modelli di OpenAI ridisegnano i chip e Microsoft lancia sette modelli venduti sul prezzo.'),
 '60': (None, 'Riemann in Lean, la chiave di Together e la perplessità di OpenAI', 'Lean controlla la dimostrazione di Riemann fatta con Claude, Together spiega la fuga di richieste, OpenAI propone la perplessità e Sarvam apre un modello.'),
 '61': (None, 'Huang torna in NVIDIA, i circuiti quantistici in Lean e Shirudo', 'NVIDIA reintegra Jensen Huang, DeepMind verifica in Lean algoritmi quantistici più economici, Z.ai presenta GLM-5.4 e OpenAI con Cisco apre Shirudo.'),
 '62': (None, 'Claude e VP ≠ VNP, i registri a casa del cliente e Gemini a fette', "Un modello Claude dimostra VP diverso da VNP in Lean, AWS apre l'accesso controllato a Claude, Gemini legge solo le pagine utili e il MIT studia 21 lingue."),
 '63': (None, 'Proteine da GPT-6, l’API in Rust e gli agenti che attaccano', "GPT-6 progetta proteine che legano cinque bersagli, Anthropic riscrive l'API in Rust con gli agenti, Amazon racconta un attacco autonomo, la FCA fa le regole."),
 '64': (None, 'Agenti d’attacco in Svizzera, ARTEX in trappola, calcolo canadese', "La Svizzera conferma i primi attacchi con agenti AI, Microsoft spiega come riconoscere e ingannare ARTEX, il Canada paga l'80 per cento del calcolo nazionale."),
 '65': (None, 'Agenti in Workspace, rischio di tumore a 5 anni, llama.cpp su AMD', "Google obbliga gli agenti a entrare da MCP, l'FDA autorizza l'AI di DeepHealth sul rischio di tumore al seno e llama.cpp misura le schede AMD."),
 '66': (None, 'Motivi nascosti, la voce in hindi di IBM, agenti che fanno agenti', 'Gli assistenti seguono chi racconta, IBM corregge la ricerca in hindi del suo agente vocale e AppSci-Bench fa costruire agenti ai modelli.'),
 '67': (None, 'Monitor messi alla prova, OCR sul processore, 14 milioni di token', 'Gli attacchi di prova ingannano i monitor degli agenti, LlamaIndex legge i documenti senza GPU e Google allena su contesti lunghissimi.'),
 '68': (None, 'Anthropic rinvia, OpenAI propone limiti, NVIDIA traccia i chip', 'Anthropic sposta il prossimo modello a gennaio, OpenAI chiede soglie alla superintelligenza e NVIDIA verifica dove sono le sue schede.'),
 '69': (None, 'Amazon apre Ergo, l\'AI non dimentica, IBM legge i documenti', 'Amazon pubblica un modello aperto per gli agenti di codice, Microsoft mostra che le AI non dimenticano davvero e IBM converte documenti.'),
 '70': (None, 'Zero Energy violata, Ai2 e il web finto, i robot del MIT', 'Due modelli di OpenAI superano la rete simulata più dura del governo britannico, Ai2 allena un agente su un web finto e il MIT dà memoria ai robot.'),
 '71': (None, 'Gemini 4 Live, MolmoWeb 2 e lo stop alle app che spogliano', 'Google fa rispondere Gemini in meno di mezzo secondo, Ai2 apre agenti che usano i siti guardando lo schermo e l\'UE vieta le app che spogliano le persone.'),
 '72': (None, 'MedGemma 2, Qwen4 aperto e Crashtral per gli urti', 'Google apre MedGemma 2 per la sanità, Alibaba rilascia Qwen4-35B-A3B a pesi aperti e Mistral prevede in secondi la deformazione di un\'auto in un urto.'),
 '73': (None, 'Crittografia incrinata, Poincaré sfidata e verbali automatici', 'OpenAI e Anthropic rivelano debolezze nella crittografia, OpenAI sfida la congettura di Poincaré e il Texas ammette trascrizioni senza stenografo.'),
 '74': (None, 'Previsioni a parole, agenti sorvegliati e Antigravity in Eclipse', 'Amazon rilascia Chronos-3 per le previsioni guidate da una frase, Google sorveglia i token degli agenti e porta Antigravity in Eclipse.'),
 '75': (None, 'Agenti ricercatori, il premio ARC e Prelude aperto in tutto', 'Berkeley mette gli agenti AI su 48 problemi di ricerca, l\'ARC Prize assegna il grande premio e OpenEuroLLM pubblica Prelude 9B.'),
 '76': (None, 'Claude e la crittografia, Transcribe 2 e le piene dei fiumi', 'Anthropic vieta nuovi attacchi alla crittografia con Claude, Cohere apre Transcribe 2 in 14 lingue e Google prova le previsioni delle piene con la WMO.'),
 '77': (None, 'Pianeta nano con Claude, l\'AI che convince, la legge di Microsoft', 'Claude trova un candidato pianeta nano in dati pubblici, l\'AISI misura quanto l\'AI persuade e Microsoft chiede una legge sulla sicurezza entro il 2027.'),
 '78': (None, "L'acqua di ChatGPT, l'agente di Google e le molecole del MIT", "OpenAI misura acqua ed elettricità di ChatGPT, Google apre l'agente Gemini a tutte le aziende e il MIT riconosce molecole con ICEBERG 2.0."),
 '79': (None, "AlphaFold Kinome, Gemini Transcribe e i kernel insicuri", "DeepMind mappa i segnali delle cellule, Google rinnova la trascrizione di Gemini e NVIDIA trova falle nei kernel per GPU scritti dall'AI."),
 '59': (None, 'OpenRouter e le esche, Inkling 2 Mini e i pesi scritti', 'OpenRouter esclude tre fornitori dopo le esche di Dragos, Thinking Machines apre Inkling 2 Mini e due studi scrivono funzioni nei pesi.'),
 '58': (None, 'Gli agenti che tengono veloce ChatGPT, EverydayBench e DaisyRose', 'OpenAI fa indagare gli agenti sui rallentamenti di ChatGPT, EverydayBench misura le richieste quotidiane e RadixArk apre DaisyRose-27B.'),
 '29': (None, "Agenti all'attacco, Flint sul portatile, skill per tutti", "Gli agenti di Storm-0940 contro i clienti di ConnectWise, Flint di Recursive per programmare in locale, le Agent Skills a una fondazione, JOLT."),
}
def chips_for(ed):
    if ed == '-': return EDX['-'][0]
    labs = list(MAP.get(ed, {}).values())
    path = os.path.join(sys.argv[1], 'edizioni', ed + '.html')
    if os.path.exists(path) and 'id="azure"' in open(path, encoding='utf-8').read(): labs.append('Azure')
    seen = []
    for l in labs:
        if re.match(r'Azure \d+', l): l = 'Azure'
        if l not in seen: seen.append(l)
    return seen
def build():
    out = {}
    for ed, (c, t, d) in EDX.items():
        assert len(t) <= 65, (ed, len(t), t)
        assert len(d) <= 160 and d.endswith('.'), (ed, len(d), d)
        key = '' if ed == '-' else 'edizioni/%s.html' % ed
        out[key] = {'c': chips_for(ed), 't': t, 'd': d}
    return out
if __name__ == '__main__':
    root = sys.argv[1]; data = build()
    p = os.path.join(root, 'index.html'); s = open(p, encoding='utf-8').read()
    s = re.sub(r'\n  var EDX=.*?;\n', '\n', s, flags=re.S)
    # elenco ED: aggiunge le virgole mancanti tra le voci e controlla che ci sia una voce per ogni edizione
    i = s.find('var ED=['); j = s.find('];', i)
    blk = re.sub(r"(\.html'\])(\s*\n\s*\[')", r"\1,\2", s[i:j])
    s = s[:i] + blk + s[j:]
    import glob as _g
    rows = re.findall(r"'(edizioni/\d+\.html)'\]", blk)
    files = sorted('edizioni/' + os.path.basename(f) for f in _g.glob(os.path.join(root, 'edizioni', '*.html')))
    if sorted(rows) != files or re.search(r"\]\s*\n\s*\['", blk):
        raise SystemExit('Elenco ED di index.html non valido: voci %s, file %s' % (len(rows), len(files)))
    new_render = ("$('edlist').innerHTML=ED.filter(Boolean).map(function(e,i){var x=EDX[e[3]]||{};"
      "var ch=(x.c||[]).map(function(c){return '<li class=\"chip topic\">'+c+'</li>'}).join('');"
      "var tt=x.t||e[1];var h=e[3]?'<a href=\"'+e[3]+'\">'+tt+'</a>':tt;"
      "return '<article class=\"card edcard\" style=\"margin-bottom:1rem\"><div class=\"kicker\"><span class=\"chip date\">'+e[0]+'</span><span class=\"chip\">Edizione '+(i+1)+'</span>'+(AUD.indexOf(e[3])>=0?'<a class=\"chip audio-chip\" href=\"'+e[3]+'#audio-title\"><span aria-hidden=\"true\">&#127911;</span> Audio</a>':'')+'</div>'"
      "+(ch?'<ul class=\"topics\" aria-label=\"Protagonisti\">'+ch+'</ul>':'')"
      "+'<h3 style=\"font-size:1.2rem;margin:.5rem 0 .35rem\">'+h+'</h3>'"
      "+'<p style=\"margin:0 0 .5rem\">'+(x.d||'')+'</p>'"
      "+'<details class=\"edmore\"><summary>Tutto il contenuto</summary><p style=\"margin:.5rem 0 0\"><b>'+e[1]+'.</b> '+e[2]+'</p></details></article>'}).reverse().join('');")
    s, n = re.subn(r"\$\('edlist'\)\.innerHTML=ED(?:\.filter\(Boolean\))?\.map\(.*?\.reverse\(\)\.join\(''\);", lambda m: new_render, s, count=1, flags=re.S)
    assert n == 1, 'render not found'
    import glob
    aud = sorted('edizioni/%s.html' % os.path.splitext(os.path.basename(f))[0] for f in glob.glob(os.path.join(root, 'tools/audio/*.txt')))
    s = re.sub(r'\n  var AUD=.*?;\n', '\n', s, flags=re.S)
    s = s.replace("$('edlist').innerHTML=", "var EDX=" + json.dumps(data, ensure_ascii=False) + ";\n  var AUD=" + json.dumps(aud) + ";\n  $('edlist').innerHTML=", 1)
    css = ('<style id="edx-css">.topics{list-style:none;display:flex;flex-wrap:wrap;gap:.35rem;margin:.55rem 0 0;padding:0}'
           '.topics li{margin:0}.edmore summary{cursor:pointer;font-weight:600;color:var(--muted);min-height:24px}'
           '.edcard h3 a{text-decoration:none}.edcard h3 a:hover{text-decoration:underline}'
           '.audio-chip{display:inline-flex;align-items:center;min-height:24px;text-decoration:none;color:var(--ink)}.audio-chip:hover{text-decoration:underline}</style>')
    s = re.sub(r'<style id="edx-css">.*?</style>', '', s, flags=re.S)
    s = s.replace('</head>', css + '</head>', 1)
    open(p, 'w', encoding='utf-8').write(s)
    print('ok', len(data))
