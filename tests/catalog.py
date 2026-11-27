# Shared view of the menu catalog for tests: counts and prices always come from data/menu.js, never hard-coded.
import os,json
_ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
_src=open(os.path.join(_ROOT,'data','menu.js'),encoding='utf-8').read()
MENU=json.loads(_src.split('window.HDH_MENU = ',1)[1].rstrip().rstrip(';'))
PRODUCTS={p['id']:p for p in MENU['products']}
N=len(PRODUCTS)
COUNTS=[sum(1 for p in MENU['products'] if p['category']==c['id']) for c in MENU['categories']]
def price(i): return PRODUCTS[i]['price']
