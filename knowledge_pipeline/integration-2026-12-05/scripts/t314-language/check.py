"""T314: is every queued story really English? Word-list check, no model, no download. Counts and source names only; never prints article text.
English if at least 0.25 of the first 300 word tokens are common English function words. Sample: seeded random 2,000 queue items with a body of at least 30 words (read only, sqlite mode=ro). Control: 20 short non-English sentences written for this test (es, fr, de, it, pt, nl), plus 20 English sentences, to measure the check itself.
Usage: python3 check.py [seed=7]"""
import sqlite3, random, re, sys, collections
EN = set("the of and to a in is that it for on was with as be by at he she they his her are this from or an have has had not but were which we you their will would there been one all can more if its so about who what when also after than into over said says new up out them could may no do how most other some only years year first".split())
def score(t):
    w = re.findall(r"[A-Za-z']+", t)[:300]
    return (sum(1 for x in w if x.lower() in EN) / len(w)) if len(w) >= 8 else None
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 7
CTRL = ["El gobierno anunció ayer nuevas medidas para reducir la inflación en todo el país.", "Le président a déclaré que les négociations se poursuivraient la semaine prochaine à Bruxelles.", "Die Bundesregierung hat am Mittwoch ein neues Gesetz zur Förderung erneuerbarer Energien beschlossen.", "Il governo ha approvato una nuova legge per sostenere le famiglie con redditi più bassi.", "O presidente afirmou que o país vai continuar a investir na educação e na saúde pública.", "De minister heeft gisteren bekendgemaakt dat de belastingen volgend jaar niet zullen stijgen.", "Los precios del petróleo subieron con fuerza después de que se conociera la decisión del cartel.", "Les syndicats ont appelé à une grève générale pour protester contre la réforme des retraites.", "Der Kanzler traf sich am Montag mit den Vertretern der Industrie, um über die Energiepreise zu sprechen.", "La banca centrale ha deciso di mantenere invariati i tassi di interesse per il terzo mese consecutivo.", "A empresa anunciou que vai fechar três fábricas e despedir mais de mil trabalhadores até ao final do ano.", "Het kabinet wil meer geld uittrekken voor woningbouw en de bestrijding van de armoede.", "Millones de personas salieron a las calles para exigir elecciones libres y justas en el país.", "L'opposition a dénoncé un projet de loi qui menace selon elle les libertés fondamentales des citoyens.", "Die Opposition kritisierte den Haushaltsentwurf als unsozial und fordert umfangreiche Änderungen.", "Gli esperti avvertono che la siccità potrebbe causare gravi danni all'agricoltura nei prossimi mesi.", "Os cientistas descobriram uma nova espécie de peixe nas águas profundas do oceano Atlântico.", "De politie heeft drie verdachten gearresteerd na de overval op een juwelierszaak in het centrum.", "La selección ganó el partido por dos goles a cero y se clasificó para la final del torneo.", "Le gouvernement a annoncé un plan de relance de plusieurs milliards d'euros pour soutenir l'économie."]
ENG = ["The government announced new measures on Tuesday to bring down inflation across the country.", "The president said the talks would continue next week in Brussels with all sides at the table.", "Oil prices rose sharply after the decision of the cartel became known to the markets.", "The company said it will close three factories and cut more than a thousand jobs by the end of the year.", "Scientists have found a new species of fish in the deep waters of the Atlantic Ocean, researchers said."]
cs = [score(x) for x in CTRL]; es = [score(x) for x in ENG]
print("control non-English: flagged %d of %d (scores max %.2f) | control English: passed %d of %d (scores min %.2f)" % (sum(1 for s in cs if s is None or s < .25), len(cs), max(s for s in cs if s is not None), sum(1 for s in es if s is not None and s >= .25), len(es), min(es)))
c = sqlite3.connect("file:/workspace/data/newsreader/queue.sqlite?mode=ro", uri=True)
rows = c.execute("select id, source, lang, body from items where body is not null and length(body) > 150").fetchall(); random.Random(seed).shuffle(rows); n = fail = skip = 0; langs = collections.Counter(); bysrc = collections.Counter(); tot_src = collections.Counter(); scores = []
for _id, src, lang, body in rows:
    if n >= 2000: break
    if len(body.split()) < 30: skip += 1; continue
    s = score(body)
    if s is None: skip += 1; continue
    n += 1; langs[lang] += 1; tot_src[src] += 1; scores.append(s)
    if s < .25: fail += 1; bysrc[src] += 1
scores.sort()
print("sampled %d stories (seed %d; %d skipped as under 30 words) | feed language tags %s | fail the English check: %d (%.2f%%) | score p1 %.2f, median %.2f" % (n, seed, skip, dict(langs), fail, 100 * fail / n, scores[len(scores) // 100], scores[len(scores) // 2]))
print("failures by source (source: fails of sampled):", [(s, k, tot_src[s]) for s, k in bysrc.most_common(8)])
# diagnosis of the failures, counts only: tokens in the first 300, share of non-ASCII letters, share of digits, and how many stopwords from a second tiny list of other languages appear
OTHER = set("el la los las de del que y en un una es por con para se su al lo como más pero sus le les des du et est une pour dans qui sur pas ce der die das und ist nicht mit den dem ein eine zu auf von für sich il di che non per sono è un una os as da do em uma não que se com para por mais van het een niet zijn voor met op aan ook maar".split())
rows2 = rows; k = 0; diag = []   # same shuffled order as the sample above (rows was shuffled in place)
for _id, src, lang, body in rows2:
    if k >= 2000: break
    if len(body.split()) < 30: continue
    s = score(body)
    if s is None: continue
    k += 1
    if s < .25:
        w = re.findall(r"[A-Za-z']+", body)[:300]; head = body[:1500]; letters = [ch for ch in head if ch.isalpha()]
        na = sum(1 for ch in letters if ord(ch) > 127) / max(1, len(letters)); dg = sum(1 for ch in head if ch.isdigit()) / max(1, len(head)); oth = sum(1 for x in w if x.lower() in OTHER) / max(1, len(w))
        diag.append((round(s, 2), len(w), round(na, 3), round(dg, 3), round(oth, 2)))
print("failure diagnosis (score, English-letter tokens, non-ASCII letter share, digit share, other-language stopword share), %d failures:" % len(diag))
looks_other = [d for d in diag if d[4] >= 0.15 or d[2] >= 0.03]
print("  look non-English (other-language stopword share >= 0.15 or non-ASCII letters >= 3 percent): %d of %d" % (len(looks_other), len(diag)))
print("  short (under 60 English-letter tokens): %d | digit share >= 0.1: %d | the rest (English-looking, low function words): %d" % (sum(1 for d in diag if d[1] < 60), sum(1 for d in diag if d[3] >= .1), sum(1 for d in diag if d[1] >= 60 and d[3] < .1 and d not in looks_other)))
print("  all:", sorted(diag)[:38])
