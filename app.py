"""Dellivery NDR Rescue — local demonstration, standard library only."""
import json, os, re, sqlite3, time, threading, hashlib
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parent
DB=os.environ.get('DB_PATH',str(ROOT/'rescue.db'))
LOCK=threading.RLock()
IST=timezone(timedelta(hours=5,minutes=30))
BRAND=os.environ.get('BRAND_NAME','Dellivery')
REASONS=['unavailable','address','payment','refused']
TEXT={
'en':{'unavailable':'Sorry we missed you. What day and time should we re-attempt?','address':'Please share the corrected address, 6-digit PIN and landmark.','payment':'Please confirm whether the order is prepaid or cash on delivery.','refused':'Would you like to receive the parcel or decline delivery?','confirm':'Please confirm this request: ','done':'Your request has been recorded.','stop':'You have opted out. No further messages will be sent.','help':'Please provide the requested details, or type STOP to opt out.','human':'An operator will assist you.','declined':'Delivery declined. No reattempt will be scheduled.','reminder':'Reminder: please reply to confirm your delivery request.'},
'hi':{'unavailable':'आपसे संपर्क नहीं हो पाया। किस दिन और किस समय डिलीवरी करें?','address':'कृपया सही पता, छह अंकों का पिन और नज़दीकी स्थान बताएं।','payment':'कृपया बताएं कि ऑर्डर प्रीपेड है या कैश ऑन डिलीवरी।','refused':'क्या आप पार्सल लेना चाहते हैं या डिलीवरी से मना करना चाहते हैं?','confirm':'कृपया पुष्टि करें: ','done':'आपका अनुरोध दर्ज हो गया है।','stop':'आपने संदेश बंद कर दिए हैं।','help':'कृपया जानकारी दें या STOP लिखें।','human':'एक ऑपरेटर आपकी सहायता करेगा।','declined':'डिलीवरी अस्वीकार कर दी गई है।','reminder':'कृपया डिलीवरी अनुरोध की पुष्टि करें।'},
'ta':{'unavailable':'எந்த நாள், எந்த நேரத்தில் மீண்டும் டெலிவரி செய்யலாம்?','address':'சரியான முகவரி, ஆறு இலக்க அஞ்சல் குறியீடு மற்றும் அடையாளத்தைத் தெரிவிக்கவும்.','payment':'ஆர்டர் முன்பணம் செலுத்தப்பட்டதா அல்லது டெலிவரியில் பணமா என தெரிவிக்கவும்.','refused':'பார்சலைப் பெற விரும்புகிறீர்களா அல்லது மறுக்கிறீர்களா?','confirm':'தயவுசெய்து உறுதிப்படுத்தவும்: ','done':'உங்கள் கோரிக்கை பதிவு செய்யப்பட்டது.','stop':'செய்திகள் நிறுத்தப்பட்டன.','help':'விவரங்களைத் தெரிவிக்கவும் அல்லது STOP என அனுப்பவும்.','human':'ஒரு ஆபரேட்டர் உதவுவார்.','declined':'டெலிவரி மறுக்கப்பட்டது.','reminder':'கோரிக்கையை உறுதிப்படுத்தவும்.'}}

def now(): return datetime.now(IST).isoformat(timespec='seconds')
def mask(s):
 s=str(s); s=re.sub(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}','[EMAIL]',s)
 s=re.sub(r'(?<!\d)(?:\+?91[ -]?)?[6-9]\d{9}(?!\d)','[PHONE]',s)
 s=re.sub(r'(?<!\d)\d{6}(?!\d)','[PIN]',s)
 return s[:500]
def conn():
 c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c
def init():
 with conn() as c:
  c.executescript('''CREATE TABLE IF NOT EXISTS shipments(id TEXT PRIMARY KEY,reason TEXT,status TEXT,lang TEXT,stage TEXT,slot TEXT,details TEXT,prepaid TEXT,created TEXT,updated TEXT,reminded INTEGER DEFAULT 0,owner TEXT DEFAULT 'bot');
 CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY AUTOINCREMENT,sid TEXT,kind TEXT,text TEXT,at TEXT);
 CREATE TABLE IF NOT EXISTS writes(key TEXT PRIMARY KEY,sid TEXT,payload TEXT,at TEXT);''')
  if not c.execute('SELECT 1 FROM shipments LIMIT 1').fetchone():
   for i in range(1,13):
    c.execute('INSERT INTO shipments(id,reason,status,lang,stage,created,updated) VALUES(?,?,?,?,?,?,?)',(f'DLVSAMPLE{100000+i}',REASONS[(i-1)%4],'pending','en','collect',now(),now()))
def event(c,sid,kind,msg): c.execute('INSERT INTO events(sid,kind,text,at) VALUES(?,?,?,?)',(sid,kind,mask(msg),now()))
def row(c,sid):
 r=c.execute('SELECT * FROM shipments WHERE id=?',(sid,)).fetchone()
 if not r: raise ValueError('Shipment not found')
 return dict(r)
class TMS:
 """Local TMS adapter. Swap transport for the official TMS API when credentials exist."""
 def __init__(self): self.last=0
 def call(self,fn):
  for attempt in range(4):
   delay=.05-(time.monotonic()-self.last)
   if delay>0: time.sleep(delay)
   self.last=time.monotonic()
   try: return fn()
   except (TimeoutError,ConnectionError):
    if attempt==3: raise
    time.sleep(.1*2**attempt)
 def page(self,c,cursor=0,limit=5):
  def read():
   rows=c.execute('SELECT * FROM shipments ORDER BY id LIMIT ? OFFSET ?',(limit+1,cursor)).fetchall()
   return [dict(x) for x in rows[:limit]], cursor+limit if len(rows)>limit else None
  return self.call(read)
 def write(self,c,sid,action,payload):
  key=hashlib.sha256((sid+'|'+action+'|'+json.dumps(payload,sort_keys=True)).encode()).hexdigest()
  def save():
   cur=c.execute('INSERT OR IGNORE INTO writes VALUES(?,?,?,?)',(key,sid,json.dumps(payload),now()))
   if cur.rowcount: event(c,sid,'tms_write',action+' recorded')
   return bool(cur.rowcount)
  return self.call(save)
tms=TMS()
def slot_parse(s):
 s=s.lower(); date=None
 m=re.search(r'(\d{4}-\d{2}-\d{2})',s)
 if m:
  try: date=datetime.strptime(m[1],'%Y-%m-%d').date()
  except ValueError: return None
 elif 'day after tomorrow' in s or 'परसों' in s or 'நாளை மறுநாள்' in s: date=(datetime.now(IST)+timedelta(days=2)).date()
 elif 'tomorrow' in s or 'कल' in s or 'நாளை' in s: date=(datetime.now(IST)+timedelta(days=1)).date()
 elif 'today' in s or 'आज' in s or 'இன்று' in s: date=datetime.now(IST).date()
 if not date or date<datetime.now(IST).date(): return None
 period=''
 for p,words in [('morning',['morning','सुबह','காலை']),('afternoon',['afternoon','दोपहर','மதியம்']),('evening',['evening','शाम','மாலை'])]:
  if any(w in s for w in words): period=p
 m=re.search(r'(?<!\d)(\d{1,2})(?::(\d{2}))?\s*(am|pm|बजे|மணி)?',re.sub(r'\d{4}-\d{2}-\d{2}','',s))
 if m:
  h=int(m[1]); minute=int(m[2] or 0); mer=m[3] or ''
  if minute>59 or h>23 or (mer in ('am','pm') and not 1<=h<=12): return None
  if mer=='pm' and h<12: h+=12
  if mer=='am' and h==12: h=0
  if period in ('afternoon','evening') and h<12 and mer!='am': h+=12
  return f'{date} {h:02}:{minute:02} IST'
 return f'{date} {period} IST' if period else None

def conversation(c,sid,msg,lang=None):
 r=row(c,sid); lang=lang if lang in TEXT else r['lang']; t=TEXT[lang]; low=msg.strip().lower()
 event(c,sid,'customer','[address details provided]' if r['reason']=='address' else msg)
 if low in ('stop','unsubscribe','बंद','நிறுத்து'):
  c.execute("UPDATE shipments SET status='opted_out',stage='closed',updated=? WHERE id=?",(now(),sid)); event(c,sid,'system','Opt out'); return t['stop']
 if r['status'] in ('opted_out','resolved','declined'): return t['stop'] if r['status']=='opted_out' else t['done']
 if r['status']=='pending': return t['help']
 if r['owner']=='human': return t['human']
 if any(x in low for x in ['abuse','idiot','fuck','shit','human','operator','इंसान','மனிதர்']):
  c.execute("UPDATE shipments SET owner='human',status='escalated',updated=? WHERE id=?",(now(),sid)); event(c,sid,'handoff','Operator requested'); return t['human']
 stage=r['stage']; reply=t['help']; status='contacted'; slot=r['slot']; details=r['details']; prepaid=r['prepaid']
 yes=low in ('yes','confirm','हाँ','हां','हाँ पुष्टि करता हूँ।','yes confirm','ஆம்','உறுதி') or low.startswith('हाँ, पुष्टि')
 no=low in ('no','नहीं','இல்லை','decline','refuse')
 if stage=='confirm' and yes:
  status='resolved'; stage='closed'; reply=t['done']; tms.write(c,sid,'reschedule' if slot else 'correct',{'slot':slot,'details':details,'prepaid':prepaid})
 elif stage=='confirm' and no:
  stage='collect'; reply=t[r['reason']]
 elif no or low in ('refuse','not interested','मत भेजो','வேண்டாம்'):
  status='declined'; stage='closed'; reply=t['declined']; tms.write(c,sid,'decline',{})
 elif r['reason']=='refused':
  if yes: status='escalated'; stage='collect'; reply=t['human']; c.execute("UPDATE shipments SET owner='human' WHERE id=?",(sid,))
  else: reply=t['refused']
 elif r['reason']=='unavailable':
  parsed=slot_parse(msg)
  if parsed: slot=parsed; stage='confirm'; reply=t['confirm']+slot
  else: reply=t['unavailable']
 elif r['reason']=='address':
  pin=re.search(r'(?<!\d)[1-9]\d{5}(?!\d)',msg)
  if pin and len(msg)>15 and any(x in low for x in ['landmark','near','opposite','पास','सामने','அருகில்']):
   details=msg[:300]; stage='confirm'; reply=t['confirm']+'corrected address and PIN / landmark (details hidden)'
  else: reply=t['address']
 elif r['reason']=='payment':
  if any(x in low for x in ['prepaid','pre-paid','प्रीपेड','முன்பணம்']): prepaid='prepaid'; stage='confirm'; reply=t['confirm']+'prepaid'
  elif any(x in low for x in ['cod','cash on delivery','कैश','பணமாக']): prepaid='cod'; stage='confirm'; reply=t['confirm']+'COD'
  else: reply=t['payment']
 c.execute('UPDATE shipments SET status=?,stage=?,slot=?,details=?,prepaid=?,lang=?,updated=? WHERE id=?',(status,stage,slot,details,prepaid,lang,now(),sid)); event(c,sid,'assistant',reply); return reply

def api(path,method,data):
 with LOCK, conn() as c:
  if path=='/api/shipments' and method=='GET':
   allrows=[]; cursor=0
   while cursor is not None:
    part,cursor=tms.page(c,cursor); allrows.extend(part)
   for r in allrows:
    if r['details']: r['details']=mask(r['details'])
   return allrows
  sid=data.get('id',''); r=row(c,sid)
  if path=='/api/contact' and method=='POST':
   if r['status']!='pending': raise ValueError('Already contacted')
   lang=data.get('lang','en'); lang=lang if lang in TEXT else 'en'
   reply=TEXT[lang][r['reason']]; c.execute("UPDATE shipments SET status='contacted',lang=?,updated=? WHERE id=?",(lang,now(),sid)); event(c,sid,'assistant',reply); return {'reply':reply}
  if path=='/api/timeline' and method=='POST': return [dict(x) for x in c.execute('SELECT kind,text,at FROM events WHERE sid=? ORDER BY id',(sid,))]
  if path=='/api/chat' and method=='POST': return {'reply':conversation(c,sid,str(data.get('message',''))[:500],data.get('lang'))}
  if path=='/api/takeover' and method=='POST':
   if r['status'] in ('resolved','declined','opted_out'): raise ValueError('Shipment closed')
   owner='bot' if r['owner']=='human' else 'human'; c.execute('UPDATE shipments SET owner=?,status=?,updated=? WHERE id=?',(owner,'contacted',now(),sid)); event(c,sid,'handoff','Owner: '+owner); return {'owner':owner}
  if path=='/api/operator' and method=='POST':
   if r['owner']!='human' or r['status'] in ('opted_out','resolved','declined'): raise ValueError('Active human takeover required')
   action=data.get('action');
   if action not in ('resolved','declined'): raise ValueError('Invalid action')
   tms.write(c,sid,action,{'operator':True}); c.execute('UPDATE shipments SET status=?,stage=?,updated=? WHERE id=?',(action,'closed',now(),sid)); event(c,sid,'operator','Closed: '+action); return {'ok':True}
  if path=='/api/reminder' and method=='POST':
   if r['reminded'] or r['status']!='contacted' or r['owner']!='bot': raise ValueError('Reminder not eligible')
   c.execute('UPDATE shipments SET reminded=1,updated=? WHERE id=?',(now(),sid)); event(c,sid,'assistant',TEXT[r['lang']]['reminder']); return {'ok':True}
  raise ValueError('Unknown endpoint')
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*args): pass
 def send(self,status,body,typ='application/json'):
  b=body if isinstance(body,bytes) else json.dumps(body,ensure_ascii=False).encode(); self.send_response(status); self.send_header('Content-Type',typ); self.send_header('Content-Length',str(len(b))); self.send_header('Cache-Control','no-store'); self.end_headers(); self.wfile.write(b)
 def do_GET(self):
  p=urlparse(self.path).path
  if p=='/': return self.send(200,(ROOT/'static/index.html').read_bytes(),'text/html; charset=utf-8')
  if p=='/api/config': return self.send(200,{'brand':BRAND})
  if p=='/api/shipments': return self.send(200,api(p,'GET',{}))
  self.send(404,{'error':'Not found'})
 def do_POST(self):
  try:
   n=int(self.headers.get('Content-Length','0'))
   if not 0<n<=8192: raise ValueError('Invalid request size')
   d=json.loads(self.rfile.read(n)); self.send(200,api(urlparse(self.path).path,'POST',d))
  except (ValueError,KeyError,TypeError) as e: self.send(400,{'error':str(e)})
if __name__=='__main__':
 init(); print('Open http://localhost:'+os.environ.get('PORT','8000'),flush=True); ThreadingHTTPServer((os.environ.get('HOST','127.0.0.1'),int(os.environ.get('PORT','8000'))),Handler).serve_forever()
