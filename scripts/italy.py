"""Italian draws. File layouts are printed to the log so mismatches can be fixed."""
import csv, datetime, io, json, pathlib, re, struct, sys, zipfile
from update import get

ZIP = 'https://www.lottoscientifico.com/archivio/{}.zip'
LOTTO_PRIMARY = 'https://www.brightstarlottery.it/STORICO_ESTRAZIONI_LOTTO/storico.zip'
CSV = 'https://estrazioni.it/index.php?p=download&tipo={}&formato=csv'
CSV_GAMES = {'se': ('superenalotto', 6, 90), 'md': ('millionday', 5, 55), 'ej': ('eurojackpot', 5, 50)}
LOTTO_WHEELS = ('BA', 'CA', 'FI', 'GE', 'MI', 'NA', 'PA', 'RM', 'TO', 'VE', 'NZ')

def date(v):
    v = v.strip()
    for f in ('%Y%m%d', '%d/%m/%Y', '%Y-%m-%d', '%d-%m-%Y'):
        try:
            return datetime.datetime.strptime(v, f).strftime('%d/%m/%Y')
        except ValueError:
            pass

def row(d, m, b=(), tag=''):
    return {'id': f'{d} {tag}' + ','.join(map(str, m)), 'm': list(m), 'b': list(b)}

def dbf(raw):
    if len(raw) < 32:
        raise ValueError('invalid DBF header')
    n, head, size = struct.unpack('<IHH', raw[4:12])
    fields, p = [], 32
    while raw[p] != 13:
        if p + 32 > len(raw):
            raise ValueError('truncated DBF field descriptor')
        fields.append((raw[p:p+11].split(b'\0')[0].decode(), chr(raw[p+11]), raw[p+16]))
        p += 32
    print(' fields:', [f[0] for f in fields])
    for i in range(n):
        o, out = head + i * size + 1, []
        if o > len(raw):
            break
        if raw[o - 1] == 42:
            continue
        for name, kind, length in fields:
            cell = raw[o:o+length]
            if kind == 'I' and length == 4 and len(cell) == 4:
                text = str(struct.unpack('<i', cell)[0])
            else:
                text = cell.decode('latin-1').strip(' \0')
            out.append((name, kind, text))
            o += length
        yield out

def from_dbf(name, count):
    z = zipfile.ZipFile(io.BytesIO(get(ZIP.format(name))))
    rows = []
    for i, r in enumerate(dbf(z.read(next(f for f in z.namelist() if f.lower().endswith('.dbf'))))):
        if i == 0:
            print(' first record:', r)
        d = next((date(v) for _, _, v in r if date(v)), None)
        nums = [int(float(v or 0)) for _, kind, v in r
                if kind in 'NFIC' and not date(v) and re.fullmatch(r'(\d{1,3}(\.0*)?)?', v)]
        if d and len(nums) >= count:
            rows.append((d, nums[-count:]))
    return sorted(rows, key=lambda x: x[0][6:] + x[0][3:5] + x[0][:2])

def lotto():
    try:
        draws = from_lotto_primary()
    except Exception as e:
        print(' lotto primary failed:', e)
        draws = from_dbf('lotto', 55)
    out = []
    for d, nums in draws[-300:]:
        for w in range(11):
            m = nums[w*5:w*5+5]
            if all(1 <= v <= 90 for v in m):
                out.append(row(d, m, tag=f'w{w} '))
    return out

def ten():
    return [row(d, m) for d, m in from_dbf('10elotto', 20)[-3000:] if all(1 <= v <= 90 for v in m)]

def from_lotto_primary():
    z = zipfile.ZipFile(io.BytesIO(get(LOTTO_PRIMARY)))
    member = next(f for f in z.namelist() if f.lower().endswith('.txt'))
    text = z.read(member).decode('ascii', 'strict')
    draws = {}
    for line in text.splitlines():
        fields = line.strip().split('\t')
        if len(fields) != 7:
            continue
        d = date(fields[0].replace('/', '-'))
        wheel = fields[1].upper()
        if d is None or wheel not in LOTTO_WHEELS:
            continue
        try:
            numbers = [int(v) for v in fields[2:]]
        except ValueError:
            continue
        if len(numbers) == 5 and all(1 <= v <= 90 for v in numbers):
            draws.setdefault(d, {})[wheel] = numbers
    rows = [
        (d, sum((draws[d].get(w, []) for w in LOTTO_WHEELS), []))
        for d in draws
        if all(w in draws[d] for w in LOTTO_WHEELS)
    ]
    return sorted(rows, key=lambda x: x[0][6:] + x[0][3:5] + x[0][:2])

def from_csv(tipo, k, top):
    text = get(CSV.format(tipo)).decode('utf-8-sig', 'ignore')
    lines = text.strip().splitlines()
    print(' sample:', lines[:3])
    if not lines or lines[0].lstrip().startswith('<'):
        return []
    sep = max(';,\t', key=lines[0].count)
    table = list(csv.reader(lines, delimiter=sep))
    head = [h.lower() for h in table[0]]
    skip = {i for i, h in enumerate(head) if re.search('conc|anno|data|estraz', h)}
    out = []
    for r in table:
        d = next((date(v) for v in r if date(v)), None)
        nums = [int(v) for i, v in enumerate(r) if i not in skip and v.strip().isdigit() and len(v.strip()) <= 2]
        if d and len(nums) >= k and len(set(nums[:k])) == k and all(1 <= v <= top for v in nums[:k]):
            out.append(row(d, nums[:k], nums[k:k+(2 if tipo == 'eurojackpot' else 1)]))
    return out

def main():
    data, failed, meta = pathlib.Path('data'), [], {}
    data.mkdir(exist_ok=True)
    jobs = {'lo': lotto, 'tl': ten}
    jobs.update({g: (lambda a=a: from_csv(*a)) for g, a in CSV_GAMES.items()})
    for game, job in jobs.items():
        print(game)
        try:
            draws = job()
        except Exception as e:
            print(' failed:', e)
            draws = []
        print(' ', len(draws), 'draws')
        if draws:
            (data / f'{game}.json').write_text(json.dumps(draws, separators=(',', ':')))
            meta[game] = datetime.date.today().isoformat()
        else:
            failed.append(game)
    f = data / 'meta.json'
    f.write_text(json.dumps({**(json.loads(f.read_text()) if f.exists() else {}), **meta}))
    if failed:
        sys.exit('No data for: ' + ', '.join(failed))

if __name__ == '__main__':
    main()
