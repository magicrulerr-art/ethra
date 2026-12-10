# -*- coding: utf-8 -*-
"""
export_static.py — ROADMAP P1.5: bake the live site into a static mirror
for GitHub Pages (https://magicrulerr-art.github.io/ethra/).

The Flask server is the canonical writing environment; this script is a
READ-ONLY consumer of it. It imports server.py, calls every public view
function under a root request context, rewrites absolute /static/ and
/api/ references to the /ethra/ mount (the shape Pages serves at), and
emits a self-contained _pages/ tree:

    _pages/index.html            landing + all sections (lazy fetches baked)
    _pages/map/index.html        the canon map viewer
    _pages/api/...               every API response as a static file
    _pages/static/...            the asset tree, pruned for Pages:
                                 node_modules/azgaar_src build dirs excluded
                                 at copy time, then a reference-driven sweep
                                 deletes files the baked documents never
                                 reference (incident 2026-12-09: every deploy
                                 pinned a ~508 MB artifact)

Frontend fetch paths already use /ethra/api/... so the baked tree is a
drop-in mirror. The write-only dev endpoint (/api/map/upload) is NOT
exported — it stays local-Flask exclusive.

Usage:  python tools/export_static.py        (no running server needed)
Output: ethra_site/_pages/
"""
import importlib.util
import json
import os
import re
import shutil
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, '_pages')
ROOT = '/ethra'

# ── load server.py as a module without launching app.run() ─────────
_spec = importlib.util.spec_from_file_location(
    'ethra_server', os.path.join(BASE, 'server.py'))
srv = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(srv)

# Build-time directories the Pages runtime never fetches. azgaar_src is the
# map-forge toolchain: 860 files / ~42 MB with zero references in the baked
# tree (2026-12-09 audit).
IGNORED_STATIC_DIRS = {'node_modules', 'dist', '__pycache__', '_archive',
                       'azgaar_src'}


def _write(path_parts, text):
    path = os.path.join(OUT, *path_parts)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(text)


def _rootify_html(html):
    """Rewrite a root-mounted HTML document for the /ethra/ mount."""
    html = srv.rewrite_static_paths(html, ROOT)
    html = html.replace("'/static/", "'" + ROOT + "/static/")
    html = html.replace('"/static/', '"' + ROOT + '/static/')
    # site-nav links
    html = html.replace('href="/"', 'href="%s/"' % ROOT)
    html = html.replace('href="/map/"', 'href="%s/map/"' % ROOT)
    html = html.replace('href="/?', 'href="%s/?' % ROOT)
    return html


def _call(view, *args):
    """Invoke a view function; return (status, body_text, is_json)."""
    rv = view(*args)
    if isinstance(rv, tuple):
        body, status = rv[0], rv[1]
    else:
        body, status = rv, 200
    if hasattr(body, 'get_data'):
        is_json = 'json' in (body.mimetype or '')
        return status, body.get_data(as_text=True), is_json
    return status, body, False


def _bake_json(name_parts, view, *args):
    status, text, is_json = _call(view, *args)
    if status != 200:
        print('  [skip] %s (HTTP %s)' % ('/'.join(name_parts), status))
        return False
    if is_json:
        data = json.loads(text)
        text = json.dumps(data, ensure_ascii=False)
    text = text.replace('/static/', ROOT + '/static/')
    _write(['api'] + list(name_parts), text)
    return True


# ── reference-driven sweep (see main()) ─────────────────────────────────
# Incident 2026-12-09 (Ainz-sama's warning, relayed by Aura): eleven ~508 MB
# deploy artifacts filled the account-wide 500 MB Actions cap. The bundle
# audit found ~137 MB of unreferenced images (superseded cover versions,
# orphan audit jpg/webp, prompt-record md), ~53 MB of .map authoring data
# the viewer never fetches, and whole raw/ screenshot folders. After baking,
# scan every text document in the mirror for asset references and delete
# unreferenced files under static/images and static/maps. The source trees
# under static/ are never touched — the sweep only prunes the _pages mirror.
REF_RX = re.compile(
    r'[A-Za-z0-9_./${}%-]+\.(?:png|jpe?g|webp|svg|map|geojson)',
    re.IGNORECASE)
REF_SCAN_EXTS = ('.html', '.js', '.json', '.css', '.ts')
# Runtime-constructed asset paths invisible to the text scan: arc5_timeline.js
# probes '/ethra/static/images/arc5-med-<id>-<ver>.png' with an Image()
# onload/onerror search, trying versions in this fixed priority order per
# medallion chapter (MED_CHAPTERS_ABS = 1, 5, 11, 19, 22); the first version
# on disk wins. Mirror that resolution here so the sweep keeps exactly the
# file the probe will find — and prunes the shadowed older versions.
MED_ORDER = ['v101', 'v100', 'v99', 'v98', 'v97', 'v96', 'v95',
             'v9', 'v8', 'v7', 'v6', 'v5', 'v4', 'v3', 'v2', 'v1']
MED_RX = re.compile(r'^arc5-med-(arc5-ch\d+)-(v\d+)\.png$', re.IGNORECASE)


def _norm_ref(v):
    """Normalize an asset reference to a path relative to static/."""
    v = v.lstrip('/.').replace('\\', '/').lower()
    i = v.find('static/')
    return v[i + 7:] if i >= 0 else v


def _sweep_unreferenced():
    """Delete unreferenced files under _pages/static/{images,maps}.

    Returns (pruned_count, pruned_bytes).
    """
    refset, nameset = set(), set()
    for dirpath, _dirs, files in os.walk(OUT):
        for f in files:
            if not f.lower().endswith(REF_SCAN_EXTS):
                continue
            try:
                with open(os.path.join(dirpath, f), encoding='utf-8',
                          errors='surrogateescape') as fh:
                    t = fh.read()
            except OSError:
                continue
            for mm in REF_RX.finditer(t):
                v = _norm_ref(mm.group(0))
                refset.add(v)
                nameset.add(v.rsplit('/', 1)[-1])

    # Resolve the arc5 medallion keeps: per chapter id, the highest-priority
    # version present on disk is the one the runtime probe will find.
    med_keep = set()
    med_seen = {}
    img_root = os.path.join(OUT, 'static', 'images')
    if os.path.isdir(img_root):
        for _dirpath, _dirs, files in os.walk(img_root):
            for f in files:
                m = MED_RX.match(f)
                if m:
                    med_seen.setdefault(m.group(1).lower(), {})[
                        m.group(2).lower()] = f
    for _cid, vers in med_seen.items():
        for v in MED_ORDER:
            if v in vers:
                med_keep.add(vers[v].lower())
                break

    pruned_n = pruned_b = 0
    static_root = os.path.join(OUT, 'static')
    for sub in ('images', 'maps'):
        root = os.path.join(static_root, sub)
        if not os.path.isdir(root):
            continue
        for dirpath, dirnames, files in os.walk(root, topdown=False):
            for f in files:
                fp = os.path.join(dirpath, f)
                rel = os.path.relpath(fp, static_root).replace(
                    '\\', '/').lower()
                if rel in refset or f.lower() in nameset \
                        or f.lower() in med_keep:
                    continue
                pruned_b += os.path.getsize(fp)
                pruned_n += 1
                os.remove(fp)
            for d in dirnames:
                dp = os.path.join(dirpath, d)
                try:
                    if not os.listdir(dp):
                        os.rmdir(dp)
                except OSError:
                    pass
    return pruned_n, pruned_b


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)

    n = 0
    with srv.app.test_request_context('/'):
        # landing page (rendered + minified exactly as Flask serves it)
        status, html, _ = _call(srv.index)
        _write(['index.html'], _rootify_html(html))
        n += 1

        # canon map viewer
        with open(os.path.join(BASE, 'static', 'ethra_map_standalone.html'),
                  encoding='utf-8') as f:
            _write(['map', 'index.html'], _rootify_html(f.read()))
        n += 1

        # ── API surface (read-only endpoints only) ──
        _bake_json(['health'], srv.health); n += 1
        _bake_json(['navigation'], srv.api_navigation); n += 1
        _bake_json(['chapters'], srv.api_chapters); n += 1
        _bake_json(['bestiary'], srv.api_bestiary); n += 1
        _bake_json(['biomes'], srv.api_biomes); n += 1
        _bake_json(['map', 'coordinates'], srv.api_map_coordinates); n += 1
        _bake_json(['places'], srv.api_places); n += 1

        for ch in json.loads(_call(srv.api_chapters)[1]):
            _bake_json(['chapter', ch['id']], srv.api_chapter, ch['id']); n += 1
        # api/world is both a list endpoint AND a directory of sections;
        # Pages resolves /ethra/api/world -> /ethra/api/world/ -> index.html
        _bake_json(['world', 'index.html'], srv.api_world_sections); n += 1
        for sec in json.loads(_call(srv.api_world_sections)[1]):
            _bake_json(['world', sec['id']], srv.api_world_section, sec['id']); n += 1
        biomes = json.loads(_call(srv.api_biomes)[1])
        for biome, names in biomes.items():
            _bake_json(['creatures', biome], srv.api_creatures_by_biome, biome); n += 1
            for name in names:
                _bake_json(['creature', biome, name],
                           srv.api_creature, biome, name); n += 1
        for p in json.loads(_call(srv.api_places)[1]):
            _bake_json(['place', p['slug']], srv.api_place, p['slug']); n += 1

    # ── static asset tree ──
    def _ignore(dir, names):
        return [x for x in names
                if x in IGNORED_STATIC_DIRS
                or x.endswith('.pyc')]
    shutil.copytree(os.path.join(BASE, 'static'),
                    os.path.join(OUT, 'static'), ignore=_ignore)

    # ── rootify copied static scripts/pages (they bypass _rootify_html) ──
    # Bare '/api/...' string literals in static .js/.html would 404 on the
    # /ethra mount (this is what broke chapter loading after the P2a monolith
    # split externalized the inline JS). Mirror rewrite_static_paths here so
    # externalized code behaves identically on Pages.
    fixed = 0
    for dirpath, _dirs, files in os.walk(os.path.join(OUT, 'static')):
        for f in files:
            if f.endswith(('.js', '.html')):
                fp = os.path.join(dirpath, f)
                with open(fp, encoding='utf-8', errors='surrogateescape') as fh:
                    t = fh.read()
                t2 = t.replace("'/api/", "'" + ROOT + "/api/") \
                      .replace('"/api/', '"' + ROOT + '/api/') \
                      .replace('`/api/', '`' + ROOT + '/api/')
                if t2 != t:
                    with open(fp, 'w', encoding='utf-8',
                              errors='surrogateescape') as fh:
                        fh.write(t2)
                    fixed += 1
    print('rootified %d static script/page file(s)' % fixed)

    pn, pb = _sweep_unreferenced()
    print('sweep: pruned %d file(s), %.1f MB (reference-driven)'
          % (pn, pb / 1e6))

    print('exported %d documents -> %s' % (n, OUT))
    total = 0
    for dirpath, _dirs, files in os.walk(OUT):
        for f in files:
            total += os.path.getsize(os.path.join(dirpath, f))
    print('total size: %.1f MB' % (total / 1e6))
    return 0


if __name__ == '__main__':
    sys.exit(main())
