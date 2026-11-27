# Shared view of the menu catalog for tests: counts and prices always come from data/menu.js, never hard-coded.
import os,json
_ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
_src=open(os.path.join(_ROOT,'data','menu.js'),encoding='utf-8').read()
MENU=json.loads(_src.split('window.HDH_MENU = ',1)[1].rstrip().rstrip(';'))
PRODUCTS={p['id']:p for p in MENU['products']}
N=len(PRODUCTS)
COUNTS=[sum(1 for p in MENU['products'] if p['category']==c['id']) for c in MENU['categories']]
def price(i): return PRODUCTS[i]['price']
_data=open(os.path.join(_ROOT,'js','data.js'),encoding='utf-8').read()
import re as _re
_fv=_re.search(r'feeVerified:\s*(true|false)',_data).group(1)=='true'; _f=_re.search(r'\bfee:\s*(null|\d+)',_data).group(1)
FEE=int(_f) if (_fv and _f!='null') else None          # delivery fee the site adds, or None = "to be confirmed"
def money(n): return f'{n:,}'.replace(',','.')+' ALL'
CATS=len(MENU['categories'])
