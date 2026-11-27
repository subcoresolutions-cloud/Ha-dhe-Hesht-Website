# 27 Nov 2026 owner updates: Wolt/Foodini buttons, hours 12:00-22:00, beer list and photos, description sentence.
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from catalog import PRODUCTS
from playwright.sync_api import sync_playwright
BASE='http://localhost:%s/index.html'%os.environ.get('PORT','8766'); res=[]
W='https://wolt.com/sq/alb/vlora/restaurant/pizzeria-ha-dhe-hesht'; F='https://foodini.al/res/pizzeria_ha_dhe_hesht'
def check(n,ok,i=''): res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ')+n,(str(i)[:300] if not ok else ''))
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for w,h in [(1280,800),(768,1024),(390,844),(320,568)]:
        c=b.new_context(viewport={'width':w,'height':h}); c.route('https://foodini.al/**',lambda r:r.fulfill(status=200,body='<title>foodini</title>',content_type='text/html')); pg=c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(BASE); pg.wait_for_selector('#bizGrid .card')
        for sel,url in [('.btn-wolt',W),('.btn-foodini',F)]:
            a=pg.eval_on_selector_all(sel,'e=>e.map(x=>({h:x.href,t:x.target,r:x.rel,txt:x.innerText.trim(),w:x.getBoundingClientRect().width,ht:x.getBoundingClientRect().height,r2:x.getBoundingClientRect().right}))')
            check(f'{w}px {sel}: 4 buttons (hero, how-to-order, about, contact) to the exact restaurant page, new tab, noopener', len(a)==4 and all(x['h']==url and x['t']=='_blank' and 'noopener' in x['r'] for x in a), a)
            check(f'{w}px {sel}: visible, >=44px tall, inside the screen', all(x['ht']>=44 and x['r2']<=w+1 for x in a), [(round(x['ht']),round(x['r2'])) for x in a])
        hero=pg.inner_text('.platforms-hero'); check(f'{w}px hero labels', 'POROSIT NË WOLT' in hero and 'POROSIT NË FOODINI' in hero, hero)
        check(f'{w}px no horizontal scroll', pg.evaluate('document.documentElement.scrollWidth<=document.documentElement.clientWidth'))
        if w==1280:
            with c.expect_page() as np_: pg.click('.platforms-hero .btn-foodini')
            check('click opens Foodini in a new tab', np_.value.url.startswith(F), np_.value.url); np_.value.close()
            k=pg.inner_text('#kontakt'); check('hours 12:00–22:00 shown, old hours gone', '12:00 deri në 22:00' in k and '11:00' not in pg.inner_text('body') and '23:00' not in pg.inner_text('body'))
            check('about text mentions Wolt and Foodini', 'Mund të na porosisni edhe në Wolt dhe Foodini!' in pg.inner_text('#aboutText'))
            pg.click('#langBtn'); pg.wait_for_timeout(200)
            check('English: buttons + sentence + hours', 'ORDER ON WOLT' in pg.inner_text('.platforms-hero') and 'You can also order from us through Wolt and Foodini!' in pg.inner_text('#aboutText') and '12:00–22:00' in pg.inner_text('#kontakt'))
            pg.click('#langBtn'); pg.wait_for_timeout(200)
            pg.click('#tabs .tab[data-cat="beer"]'); pg.wait_for_timeout(200)
            beers={e['id']:e for e in pg.eval_on_selector_all('#menuList .item','e=>e.map(x=>({id:x.dataset.id,n:x.querySelector("h3").innerText,p:x.querySelector(".price").innerText.replace(/\\u00a0/g," "),img:(x.querySelector(".media img")||{}).src||"",ok:((x.querySelector(".media img")||{}).naturalWidth||0)>0}))')}
            want={'b-elbar':('Elbar Can','180 ALL'),'b-heineken':('Heineken','250 ALL'),'b-moretti':('Moretti','250 ALL'),'b-korca':('Korça','200 ALL'),'b-amstel':('Amstel','250 ALL')}
            check('beer list is exactly the owner list with the owner prices', set(beers)==set(want) and all(beers[i]['n']==n and beers[i]['p']==p for i,(n,p) in want.items()), beers)
            pg.locator('#menuList .item[data-id=b-korca]').scroll_into_view_if_needed(); pg.wait_for_timeout(500)
            pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')"); pg.wait_for_timeout(600)
            ok=pg.evaluate("['b-korca','b-heineken','b-elbar','b-amstel'].map(i=>{const im=document.querySelector('#menuList .item[data-id='+i+'] .media img');return !!(im&&im.complete&&im.naturalWidth===640)})")
            check('photos load for Korça, Heineken, Elbar Can, Amstel (640x480)', all(ok), ok)
            pg.click('#tabs .tab[data-cat="crepe_sweet"]'); pg.wait_for_timeout(250)
            cr=pg.eval_on_selector_all('#menuList .item','e=>e.map(x=>x.querySelector("h3").innerText+"|"+x.querySelector(".price").innerText.replace(/\\u00a0/g," "))')
            check('Sweet crepes tab: 13 crepes from the owner menu, e.g. Dubai 350 ALL and Krep çokollatë 100 ALL', len(cr)==13 and 'Dubai|350 ALL' in cr and 'Krep çokollatë|100 ALL' in cr and '“Ha dhe Hesht”|450 ALL' in cr, cr)
            pg.click('#menuList .item[data-id=c-dubai] [data-act=add]'); pg.click('#cartBtn'); pg.click('#toStep2'); pg.check('input[value=delivery]')
            ft=pg.inner_text('#drawerFoot').replace('\xa0',' '); check('delivery adds 300 ALL: Dubai 350 + 300 = 650 ALL', '300 ALL' in ft and '650 ALL' in ft, ft)
            pg.keyboard.press('Escape')
            check('soft drinks priced 180 ALL unchanged where they already were', all(p['price']==180 for p in PRODUCTS.values() if p['category']=='soft_drink' and p['id'] not in ('d-spring-water','d-glina-water','d-buttermilk','d-dragon-energy-drink','d-golden-eagle-energy-drink','d-red-bull')))
        check(f'{w}px no page errors', not errs, errs); c.close()
    b.close()
print(f'{sum(res)}/{len(res)} checks passed'); print('FAILED:',[i for i,r in enumerate(res) if not r]); raise SystemExit(0 if all(res) else 1)
