import os
import pathlib
import re
from collections import defaultdict

root = pathlib.Path(r'c:\laragon\www\kayura-furniture')
search_ext = {'.php', '.blade.php', '.js', '.ts', '.vue', '.json', '.css', '.scss', '.md'}
search_files = [p for p in root.rglob('*') if p.is_file() and p.suffix in search_ext]
contents = [(str(p), p.read_text(encoding='utf-8', errors='ignore')) for p in search_files]

candidates = {}
for sub in ['app', 'resources/views', 'database/migrations', 'database/seeders', 'database/factories', 'routes', 'resources/js', 'resources/css', 'public']:
    base = root / sub
    if not base.exists():
        continue
    for p in base.rglob('*'):
        if p.is_file():
            candidates[str(p.relative_to(root)).replace('\\', '/')] = p

results = []
for rel, p in candidates.items():
    basename = os.path.basename(rel)
    name_parts = os.path.splitext(basename)[0]
    class_name = re.sub(r'[^0-9A-Za-z]', '', name_parts)
    view_dot = rel.replace('.blade.php', '').replace('resources/views/', '').replace('/', '.')
    view_slash = rel.replace('resources/views/', '').replace('.blade.php', '')
    refs = 0
    for path, text in contents:
        if path.endswith(rel):
            continue
        refs += text.count(basename)
        if class_name and rel.endswith('.php'):
            refs += text.count(class_name)
        refs += text.count(view_dot)
        refs += text.count(view_slash)
    results.append((rel, basename, class_name, view_dot, view_slash, refs, p.stat().st_size))

migration_info = []
for rel, p in candidates.items():
    if rel.startswith('database/migrations/') and rel.endswith('.php'):
        text = p.read_text(encoding='utf-8', errors='ignore')
        tables = []
        for line in text.splitlines():
            if "Schema::create('" in line or "Schema::table('" in line:
                idx = line.find("Schema::create('")
                if idx < 0:
                    idx = line.find("Schema::table('")
                if idx >= 0:
                    start = line.find("'", idx) + 1
                    end = line.find("'", start)
                    if end > start:
                        tables.append(line[start:end])
        migration_info.append((rel, tables, len(tables), len(text)))

all_tables = set()
for rel, tables, _, _ in migration_info:
    all_tables.update(tables)

table_refs = {}
for table in sorted(all_tables):
    total = 0
    pattern = re.compile(rf"\b{re.escape(table)}\b")
    for path, text in contents:
        total += len(pattern.findall(text))
    table_refs[table] = total

unused = [r for r in results if r[5] == 0]

print('TOTAL_CANDIDATES', len(results))
print('UNREFERENCED_COUNT', len(unused))
for rel, basename, class_name, view_dot, view_slash, refs, size in sorted(unused, key=lambda x: x[0])[:500]:
    print('UNUSED', rel, refs, size)
print('TABLE_REFS')
for t, n in sorted(table_refs.items(), key=lambda x: (x[1], x[0])):
    print(t, n)
