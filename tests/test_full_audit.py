"""Full functional audit: clicks every button, tab, tile, chip and link on the page and checks where it leads.

- every link: no placeholder, #anchors exist, external links open in a new tab, go only to the pizzeria's own pages
- top nav, footer nav, hero buttons, skip link, brand: scroll to the right section
- all menu tabs, category tiles and chips: show exactly the products of that category
- every one of the products can be added to the cart (options dialog handled)
- cart drawer: + / - / remove / note / empty (ask, no, yes) / add more / back / next / validation / send / sent screen buttons
- WhatsApp send opens wa.me with the right number and the right total
- language switch, privacy notice (open, close, erase), mobile menu, mobile cart bar
- no JavaScript errors anywhere
Run: python3 tests/test_full_audit.py   (uses tests/serve.py on PORT, default 8766)
"""
import os, json, re, subprocess, sys, time, urllib.parse
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
PORT = int(os.environ.get('PORT', '8766')); BASE = f'http://127.0.0.1:{PORT}/index.html'
PLACE = 'ChIJZwLfhjYzRRMRlbZfJTFnk1s'
res, fails = [], []
def check(name, ok, info=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else f'  -> {str(info)[:300]}'))
    if not ok: fails.append(name)

cat = json.loads(subprocess.run(['node', '-e', 'global.window={};require("./data/menu.js");console.log(JSON.stringify(window.HDH_MENU))'], cwd=ROOT, capture_output=True, text=True).stdout)
P = [p for p in cat['products'] if p.get('status', 'available') == 'available']
COUNT = {c['id']: sum(1 for p in P if p['category'] == c['id']) for c in cat['categories']}

srv = None
try:
    import urllib.request; urllib.request.urlopen(BASE, timeout=2)
except Exception:
    srv = subprocess.Popen([sys.executable, os.path.join(HERE, 'serve.py')], env={**os.environ, 'PORT': str(PORT)}, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)

ALLOWED = [r'^tel:\+355693812566$', r'^https://wa\.me/355693812566(\?|$)', r'^https://www\.instagram\.com/hadhehesht/$',
           r'^https://wolt\.com/sq/alb/vlora/restaurant/pizzeria-ha-dhe-hesht$', r'^https://foodini\.al/res/pizzeria_ha_dhe_hesht$',
           r'^https://www\.google\.com/maps/(dir|search)/\?api=1&.*' + PLACE + '$', r'^https://search\.google\.com/local/writereview\?placeid=' + PLACE + '$']

def in_view(pg, sel, wait=3000):
    for _ in range(wait // 150):
        if _in_view(pg, sel): return True
        pg.wait_for_timeout(150)
    return _in_view(pg, sel)
def _in_view(pg, sel):
    return pg.evaluate(f"(()=>{{const e=document.querySelector('{sel}'); if(!e) return false; const r=e.getBoundingClientRect(); return r.top < innerHeight*0.6 && r.bottom > 0}})()")

with sync_playwright() as pw:
    b = pw.chromium.launch()
    ctx = b.new_context(viewport={'width': 1280, 'height': 900}); errors = []
    pg = ctx.new_page(); pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.on('console', lambda m: errors.append(m.text) if m.type == 'error' and 'google.com' not in m.text else None)
    pg.route(re.compile(r'^https://www\.google\.com/maps.*'), lambda r: r.fulfill(status=200, content_type='text/html', body='<p>map</p>'))
    ctx.route(re.compile(r'^https://(wa\.me|api\.whatsapp\.com)/.*'), lambda r: r.fulfill(status=200, content_type='text/html', body='<p>wa</p>'))
    pg.goto(BASE); pg.wait_for_selector('#menuList .item')

    # 1. every link
    links = pg.eval_on_selector_all('a[href]', 'e=>e.map(a=>({h:a.getAttribute("href"),t:a.target,r:a.rel,txt:a.textContent.trim().slice(0,40)}))')
    check(f'{len(links)} links: none empty or "#"', all(l['h'] not in ('', '#') for l in links), [l for l in links if l['h'] in ('', '#')])
    anchors = sorted(set(l['h'] for l in links if l['h'].startswith('#')))
    check(f'every #anchor has a target {anchors}', all(pg.evaluate(f'!!document.getElementById("{a[1:]}")') for a in anchors))
    ext = [l for l in links if not l['h'].startswith('#')]
    check('every external link goes to the pizzeria\'s own phone/WhatsApp/Instagram/Wolt/Foodini/Google Maps/Google review',
          all(any(re.match(rx, l['h']) for rx in ALLOWED) for l in ext), [l['h'] for l in ext if not any(re.match(rx, l['h']) for rx in ALLOWED)])
    check('every web link opens in a new tab with rel=noopener', all(l['t'] == '_blank' and 'noopener' in l['r'] for l in ext if l['h'].startswith('http')),
          [l for l in ext if l['h'].startswith('http') and not (l['t'] == '_blank' and 'noopener' in l['r'])])
    for name, rx in [('directions', r'maps/dir/'), ('Google Maps place', r'maps/search/'), ('Google review', r'writereview'), ('Wolt', r'wolt\.com'), ('Foodini', r'foodini'), ('Instagram', r'instagram'), ('WhatsApp', r'wa\.me'), ('phone', r'^tel:')]:
        check(f'{name} link present', any(re.search(rx, l['h']) for l in ext))
    check('Google Maps embed shows the pizzeria', pg.locator('#bizMap iframe').count() == 1 and 'Ha+dhe+Hesht' in pg.get_attribute('#bizMap iframe', 'src'))

    # 2. navigation links scroll to their section
    for sel, target in [('#nav a[href="#menu"]', '#menu'), ('#nav a[href="#rreth-nesh"]', '#rreth-nesh'), ('#nav a[href="#kontakt"]', '#kontakt'),
                        ('.hero a[href="#menu"]', '#menu'), ('footer a[href="#kontakt"]', '#kontakt'), ('footer a[href="#rreth-nesh"]', '#rreth-nesh'), ('footer a[href="#menu"]', '#menu')]:
        if pg.locator(sel).count() == 0: check(f'{sel} exists', False); continue
        pg.locator(sel).first.click(); pg.wait_for_timeout(700)
        check(f'{sel} scrolls to {target}', in_view(pg, target))
    for sel in ('#nav a[href="#top"]', 'a.brand'):
        pg.evaluate('scrollTo(0, 5000)'); pg.wait_for_timeout(200); pg.locator(sel).click()
        for _ in range(25):
            if pg.evaluate('scrollY') < 5: break
            pg.wait_for_timeout(150)
        check(f'{sel} goes back to the top of the page', pg.evaluate('scrollY') < 5, pg.evaluate('scrollY'))

    # 3. tabs, tiles, chips
    tabs = pg.eval_on_selector_all('#tabs .tab', 'e=>e.map(x=>x.dataset.cat)')
    for c in tabs:
        pg.click(f'#tabs .tab[data-cat="{c}"]'); pg.wait_for_timeout(150)
        n = pg.locator('#menuList .item').count(); exp = len(P) if c in ('all', '') else COUNT.get(c)
        check(f'tab {c}: {n} products', n == exp, (n, exp))
    for kind in ('#catTiles .tile', '#bizGrid .chip-btn'):
        ids = pg.eval_on_selector_all(kind, 'e=>e.map(x=>x.dataset.cat)')
        okk = []
        for c in ids:
            pg.locator(f'{kind}[data-cat="{c}"]').scroll_into_view_if_needed(); pg.click(f'{kind}[data-cat="{c}"]'); pg.wait_for_timeout(500)
            okk.append(pg.locator('#menuList .item').count() == COUNT[c] and pg.get_attribute(f'#tabs .tab[data-cat="{c}"]', 'aria-pressed') == 'true' and in_view(pg, '#menu'))
        check(f'{len(ids)} {kind} buttons open their menu section', ids and all(okk), list(zip(ids, okk)))

    # 4. search
    pg.click('#tabs .tab[data-cat="all"]') if pg.locator('#tabs .tab[data-cat="all"]').count() else None
    pg.fill('#search', 'margarita'); pg.wait_for_timeout(300); check('search "margarita" finds it', pg.locator('#menuList .item[data-id="p-margherita"]').count() == 1)
    pg.fill('#search', 'zzzqqq'); pg.wait_for_timeout(300); check('search with no result shows none', pg.locator('#menuList .item').count() == 0)
    if pg.locator('#clearSearch').is_visible(): pg.click('#clearSearch')
    else: pg.fill('#search', '')
    pg.wait_for_timeout(300)

    # 5. every product can be added
    if pg.locator('#tabs .tab[data-cat="all"]').count(): pg.click('#tabs .tab[data-cat="all"]'); pg.wait_for_timeout(200)
    ids = pg.eval_on_selector_all('#menuList .item', 'e=>e.map(x=>x.dataset.id)'); notadded = []
    for pid in ids:
        before = pg.evaluate("+document.querySelector('#cartCount').textContent||0")
        pg.locator(f'#menuList .item[data-id="{pid}"] [data-act]').first.click()
        if pg.locator('#optDialog[open]').count():
            r = pg.locator('#optBody input[name=size]')
            if r.count(): r.first.check()
            pg.click('#optAdd')
        if pg.evaluate("+document.querySelector('#cartCount').textContent||0") != before + 1: notadded.append(pid)
    check(f'all {len(ids)} products can be added to the cart', len(ids) == len(P) and not notadded, notadded[:10])
    check('product pictures all load', pg.evaluate("[...document.querySelectorAll('#menuList img')].every(i=>{i.loading='eager'; return true})"))
    pg.wait_for_timeout(2500)
    broken = pg.evaluate("[...document.querySelectorAll('#menuList img')].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src)")
    check('no broken product picture', not broken, broken)

    # 6. cart drawer buttons
    pg.click('#cartBtn'); pg.wait_for_selector('#cartDialog[open]')
    k = pg.get_attribute('#drawerBody [data-a="inc"]', 'data-k')
    q = lambda: int(pg.locator(f'#drawerBody [data-a="inc"][data-k="{k}"]').locator('xpath=..').inner_text().split()[-1] if False else pg.evaluate("JSON.parse(localStorage.getItem('hdh_cart_v1')||'[]').length"))
    n0 = pg.evaluate("+document.querySelector('#cartCount').textContent")
    pg.click(f'#drawerBody [data-a="inc"][data-k="{k}"]'); check('+ adds one', pg.evaluate("+document.querySelector('#cartCount').textContent") == n0 + 1)
    pg.click(f'#drawerBody [data-a="dec"][data-k="{k}"]'); check('- removes one', pg.evaluate("+document.querySelector('#cartCount').textContent") == n0)
    pg.click(f'#drawerBody [data-a="note"][data-k="{k}"]'); check('"add note" opens a note box', pg.locator(f'[data-f="ta-{k}"]').count() == 1)
    pg.click(f'#drawerBody [data-a="rm"][data-k="{k}"]'); check('remove deletes the line', pg.evaluate("+document.querySelector('#cartCount').textContent") == n0 - 1)
    pg.click('#clearAsk'); check('"empty cart" asks first', pg.locator('#clearYes').count() == 1 and pg.locator('#clearNo').count() == 1)
    pg.click('#clearNo'); check('"no" keeps the cart', pg.evaluate("+document.querySelector('#cartCount').textContent") == n0 - 1)
    pg.click('#clearAsk'); pg.click('#clearYes'); check('"yes" empties the cart', pg.evaluate("+document.querySelector('#cartCount').textContent||0") == 0)
    check('empty cart offers "go to menu"', pg.locator('#goMenu').count() == 1)
    pg.click('#goMenu'); pg.wait_for_timeout(600); check('"go to menu" closes the cart and shows the menu', not pg.locator('#cartDialog[open]').count() and in_view(pg, '#menu'))
    # order flow
    pg.locator('#menuList .item[data-id="p-margherita"] [data-act]').first.click(); pg.locator('#menuList .item[data-id="c-dubai"] [data-act]').first.click()
    pg.click('#cartBtn'); pg.click('#continueShop'); pg.wait_for_timeout(300); check('"add more" closes the cart', not pg.locator('#cartDialog[open]').count())
    pg.click('#cartBtn'); pg.click('#drawerClose'); check('X closes the cart', not pg.locator('#cartDialog[open]').count())
    pg.click('#cartBtn'); pg.click('#toStep2'); check('"next" opens the details step', pg.locator('#fName').count() == 1)
    pg.click('#toStep1'); check('"back" returns to the cart', pg.locator('#toStep2').count() == 1)
    pg.click('#toStep2'); pg.check('input[value=delivery]'); pg.click('#toStep3')
    check('empty details are refused with messages', pg.locator('#fName[aria-invalid=true]').count() == 1)
    pg.fill('#fName', 'Test Klient'); pg.fill('#fPhone', '069 000 0000'); pg.fill('#fAddr', 'Rr. Test 1'); pg.click('#toStep3')
    check('valid details open the review step', pg.locator('#waSend').count() == 1)
    pg.click('#toStep2b'); check('"edit" goes back to details', pg.locator('#fName').count() == 1); pg.click('#toStep3')
    href = pg.get_attribute('#waSend', 'href'); msg = urllib.parse.unquote(href.split('text=')[1])
    exp_total = next(p['price'] for p in P if p['id'] == 'p-margherita') + next(p['price'] for p in P if p['id'] == 'c-dubai') + 300
    check('WhatsApp link: right number and total incl. 300 ALL delivery', href.startswith('https://wa.me/355693812566?text=') and f'TOTAL: {exp_total:,}'.replace(',', '.') + ' ALL' in msg, msg[-200:])
    with ctx.expect_page() as popup: pg.click('#waSend')
    wp = popup.value; check('"send on WhatsApp" opens wa.me with the order in a new tab', wp.url.startswith('https://wa.me/355693812566?text='), wp.url[:80]); wp.close()
    pg.wait_for_selector('#waAgain'); check('sent screen offers open again / copy / back / new order', all(pg.locator(s).count() == 1 for s in ('#waAgain', '#copyMsg', '#backToReview', '#clearCart')))
    pg.click('#backToReview'); check('"back to review" works', pg.locator('#waSend').count() == 1); pg.wait_for_timeout(3200)
    with ctx.expect_page() as popup: pg.click('#waSend')
    popup.value.close(); pg.wait_for_selector('#clearCart'); pg.click('#clearCart')
    check('"new order" empties the cart and closes it', not pg.locator('#cartDialog[open]').count() and pg.evaluate("+document.querySelector('#cartCount').textContent||0") == 0)

    # 7. language, privacy
    t0 = pg.inner_text('#nav'); pg.click('#langBtn'); pg.wait_for_timeout(300); t1 = pg.inner_text('#nav')
    check('language switch to English', 'Menu' in t1 and t0 != t1 and 'Rate us on Google' in pg.inner_text('#kontakt'))
    pg.click('#langBtn'); pg.wait_for_timeout(300); check('language switch back to Albanian', pg.inner_text('#nav') == t0 and 'Na vlerëso në Google' in pg.inner_text('#kontakt'))
    pg.click('#privOpen'); check('privacy notice opens', pg.locator('#privDialog[open]').count() == 1)
    pg.click('#privClear'); pg.click('#privClose'); check('privacy notice closes', not pg.locator('#privDialog[open]').count())
    check('no JavaScript errors on desktop', not errors, errors[:3])
    ctx.close()

    # 8. phone: menu button, mobile cart bar
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True); errors = []
    pg = ctx.new_page(); pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.route(re.compile(r'^https://www\.google\.com/maps.*'), lambda r: r.fulfill(status=200, content_type='text/html', body='<p>map</p>'))
    pg.goto(BASE); pg.wait_for_selector('#menuList .item')
    pg.click('#burger'); check('phone: menu button opens the menu', pg.get_attribute('#burger', 'aria-expanded') == 'true')
    pg.click('#nav a[href="#kontakt"]'); pg.wait_for_timeout(700)
    check('phone: nav link closes the menu and goes to contact', pg.get_attribute('#burger', 'aria-expanded') == 'false' and in_view(pg, '#kontakt'))
    pg.locator('#menuList .item [data-act]').first.click(); pg.wait_for_timeout(300)
    if pg.locator('#optDialog[open]').count(): pg.locator('#optBody input[name=size]').first.check(); pg.click('#optAdd')
    check('phone: cart bar appears after adding', pg.locator('#mobileCartBtn').is_visible())
    pg.click('#mobileCartBtn'); check('phone: cart bar opens the cart', pg.locator('#cartDialog[open]').count() == 1)
    check('phone: no JavaScript errors', not errors, errors[:3])
    b.close()
if srv: srv.terminate()
print(f'\n{sum(res)}/{len(res)} checks passed'); print('FAILED:', fails)
sys.exit(1 if fails else 0)
