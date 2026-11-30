import json,re,collections,pathlib,unicodedata
base=pathlib.Path(__file__).resolve().parents[1]; data=json.loads((base/'data/source-catalogue.json').read_text()); cats=json.loads((base/'data/categories.json').read_text())
def norm(s):
 return re.sub('[^a-z0-9]','',re.sub(r'(\d+)\s*(gms?|grams?)\b',r'\1g',s.lower()))
merge=[['AJWA DATES','AJWA DATE'],['MEDJOUL DATES 500g','MEDJOUL DATE 500g'],['KISMIS AFGHAN','Afghan Kismis'],['KISMIS INDIAN','Indian Kismis'],['APRICOTS TURKISH','ApricotsTurkish'],['CLOVES','Laving/ Clove'],['Bedki Chilly','Bedky Chilly'],['Jeera/ Cumin Seeds','Jiru/ Cumin Seeds'],['SUNTH POWDER','Sunth Pwdr/ Dry Ginger'],['SESAME SEED','Til/ Sesame Seeds']]; remap={norm(x):norm(g[0]) for g in merge for x in g}; groups={}
for d in data: groups.setdefault(remap.get(norm(d['original_name']),norm(d['original_name'])),[]).append(d)
assert len(groups)==203
aliases=[(r'cashew|kaju','kaju काजू કાજુ cashewnut cashews'),(r'almond|badam|mamro','badam बादाम બદામ almond'),(r'kismis|grape','raisins kishmish kismis किशमिश દ્રાક્ષ'),(r'jeera|jiru|cumin','jeera jiru जीरा જીરું cumin'),(r'haldi|turmeric','haldi हल्दी હળદર turmeric'),(r'coriander|corriander|dhania|dhana','dhania dhana धनिया ધાણા coriander'),(r'clove|laving|lavang','cloves laung लौंग લવિંગ lavang'),(r'elaichi|elachi|cardamon','elaichi इलायची એલચી cardamom'),(r'cinnamon|dalchini|tej/','dalchini दालचीनी તજ cinnamon'),(r'chilly|chilli|mirch|khandela|kandela','chilli chili mirchi mirch मिर्च મરચું'),(r'fenugreek|methi','methi मेथी મેથી fenugreek'),(r'variali|variyali|fennel|saunf|soaf','saunf fennel सौंफ વરિયાળી'),(r'black pepper|kala mari','kali mirch black pepper काली मिर्च મરી'),(r'asafoetida|hing','hing हींग હીંગ'),(r'anjeer','fig figs अंजीर અંજીર'),(r'pista','pistachio pista पिस्ता પિસ્તા'),(r'walnut','akhrot अखरोट અખરોટ'),(r'saffron','kesar केसर કેસર'),(r'sesame|til/','til तिल તલ sesame'),(r'dates|kharek','khajur खजूर ખજૂર'),(r'masala|sambhariyo','masala masali मसाला મસાલા')]
products={}; rows=[]
for i,ds in enumerate(groups.values(),1):
 d=ds[0]; name=' '.join(d['original_name'].split()); label=name.title(); cat=d['suggested_category']; key=f'p{i:03d}'; grade='Standard'; pack=d.get('explicit_pack_grams') or ''; gram=int(pack) if str(pack).isdigit() else None
 m=re.match(r'CASHEW NUT W\s*(\d+)',name,re.I)
 if m:key='cashews';label='Cashew Nuts / Kaju';grade='W'+m[1]
 elif re.match(r'ALMONDS (REGULAR|BIG)$',name,re.I):key='almonds';label='Almonds / Badam';grade=name.split()[-1].title()
 terms=' '.join(x['original_name'] for x in ds); terms+=' '+' '.join(a for pat,a in aliases if re.search(pat,terms,re.I));
 if key not in products:products[key]={'id':key,'name':label,'category':cat,'aliases':terms,'description':'Catalogue selection. Availability and current rates are confirmed by our team.','image_key':'','active':1,'version':1,'variants':[]}
 else: products[key]['aliases']+=' '+terms
 # retain explicit packs; where absent, demonstration-only choices, clearly marked.
 packs=[gram] if gram else ([1] if cat=='Saffron' else [250,500,1000,5000]);
 for g in packs:
  p=f'{g//1000} kg' if g>=1000 and g%1000==0 else f'{g} g'; sku=f'BK-{i:03d}-{g}G'; products[key]['variants'].append({'id':sku,'sku':sku,'grade':grade,'pack_label':p,'pack_grams':g,'price_paise':None,'sale_paise':None,'gst_bps':None,'active':1,'provisional':0 if gram else 1})
 rows.append({'draft_id':f'BKM-STG-{i:04d}','product_id':key,'name':name,'source_ids':[x['source_id'] for x in ds],'category':cat,'pack_grams':gram,'note':'Confirm all units/grades and availability before production'})
(base/'data/catalogue-master.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)); (base/'data/products.json').write_text(json.dumps(list(products.values()),ensure_ascii=False,indent=2))
def q(x):return "'"+str(x).replace("'","''")+"'"
sql=['-- Demo catalogue only. No source prices or real customer data.']
for cat in cats:sql.append(f'INSERT OR IGNORE INTO categories(name) VALUES ({q(cat)});')
for p in products.values():
 sql.append('INSERT OR IGNORE INTO products(id,name,category,aliases,description,image_key,active,version) VALUES ('+','.join(q(p[k]) for k in ['id','name','category','aliases','description','image_key'])+',1,1);')
 for v in p['variants']:sql.append('INSERT OR IGNORE INTO variants(id,product_id,sku,grade,pack_label,pack_grams,provisional,active) VALUES ('+','.join([q(v['id']),q(p['id']),q(v['sku']),q(v['grade']),q(v['pack_label']),str(v['pack_grams']),str(v['provisional']),'1'])+');')
(base/'db/002-demo-catalogue.sql').write_text('\n'.join(sql)+'\n');print('source',len(data),'master',len(rows),'products',len(products),'variants',sum(len(p['variants']) for p in products.values()))
