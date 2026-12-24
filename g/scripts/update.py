import csv, datetime, io, json, pathlib, re, sys, urllib.request, zipfile
API = 'https://www.sto.api.fdj.fr/anonymous/service-draw-info/v3/documentations/'
GAMES = {  # name: (history page slug, main numbers, max, fallback file ids)
    'loto': ('loto', 5, 49, ['1a2b3c4d-9876-4562-b3fc-2c963f66afp6']),
    'em': ('euromillions-my-million', 5, 50, []),
    'ed': ('eurodreams', 6, 40, [])}
SLUGS = {'em': ['euromillions-my-million', 'euromillions']}

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    return urllib.request.urlopen(req, timeout=60).read()

def links(game, slug, fallback):
    found = set(fallback)
    for s in SLUGS.get(game, [slug]):
        try:
            page = get(f'https://www.fdj.fr/jeux-de-tirage/{s}/historique').decode('utf8', 'ignore')
            found |= set(re.findall(r'service-draw-info(?:/|\\u002F)v3(?:/|\\u002F)documentations(?:/|\\u002F)([0-9a-z-]{36})', page))
        except Exception as e:
            print(game, s, 'page failed:', e)
    return [API + i for i in sorted(found)]

def parse(text, k, top):
    rows = csv.reader(io.StringIO(text), delimiter=';')
    head = [h.strip().lower() for h in next(rows)]
    col = lambda p: [i for i, h in enumerate(head) if re.fullmatch(p, h)]
    main, bonus = col(r'boule_?\d+'), col(r'numero_chance|etoile_\d|numero_dream')
    date = col('date_de_tirage') or col('.*date.*')
    if len(main) != k or not date:
        return []
    out = []
    for r in rows:
        try:
            m, b = [int(r[i]) for i in main], [int(r[i]) for i in bonus]
            d = r[date[0]].strip()
            if re.fullmatch(r'\d{8}', d):
                d = f'{d[6:]}/{d[4:6]}/{d[:4]}'
        except (ValueError, IndexError):
            continue
        if all(1 <= v <= top for v in m):
            out.append({'id': d + ' ' + ','.join(map(str, m)), 'm': m, 'b': b})
    return out

def main():
    data, failed, meta = pathlib.Path('data'), [], {}
    data.mkdir(exist_ok=True)
    for game, (slug, k, top, fallback) in GAMES.items():
        path = data / f'{game}.json'
        draws = {d['id']: d for d in (json.loads(path.read_text()) if path.exists() else [])}
        got = 0
        for url in links(game, slug, fallback):
            try:
                z = zipfile.ZipFile(io.BytesIO(get(url)))
                for n in z.namelist():
                    new = parse(z.read(n).decode('latin-1'), k, top)
                    got += len(new)
                    draws.update({d['id']: d for d in new})
            except Exception as e:
                print(game, url, 'failed:', e)
        print(game, got, 'downloaded,', len(draws), 'stored')
        if got:
            path.write_text(json.dumps(list(draws.values()), separators=(',', ':')))
            meta[game] = datetime.date.today().isoformat()
        else:
            failed.append(game)
    old = data / 'meta.json'
    old.write_text(json.dumps({**(json.loads(old.read_text()) if old.exists() else {}), **meta}))
    if failed:
        sys.exit('No data for: ' + ', '.join(failed))

if __name__ == '__main__':
    main()
