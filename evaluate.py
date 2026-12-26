"""Synthetic deterministic evaluation; not real delivery outcomes."""
import sys,tempfile,os,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import app

def main():
 with tempfile.TemporaryDirectory() as d:
  app.DB=os.path.join(d,'eval.db'); app.init(); total=resolved=declined=opted=0
  for i in range(300):
   sid=f'EVAL{i:04d}'; reason=app.REASONS[i%4]; lang=['en','hi','ta'][i%3]
   with app.conn() as c:
    c.execute('INSERT INTO shipments(id,reason,status,lang,stage,created,updated) VALUES(?,?,?,?,?,?,?)',(sid,reason,'pending',lang,'collect',app.now(),app.now()))
   def call(path,**kw): return app.api('/api/'+path,'POST',dict(id=sid,**kw))
   call('contact',lang=lang)
   if i%10==0: call('chat',message='STOP')
   elif reason=='refused': call('chat',message='no')
   else:
    msg={'unavailable':{'en':'tomorrow morning 10 am','hi':'कल सुबह 10 बजे','ta':'நாளை காலை 10 மணி'}[lang], 'address':'12 Example Street 560001 near park','payment':'prepaid'}[reason]
    call('chat',message=msg); call('chat',message='yes')
   with app.conn() as c: status=app.row(c,sid)['status']
   total+=1; resolved+=status=='resolved'; declined+=status=='declined'; opted+=status=='opted_out'
  print(json.dumps({'synthetic_conversations':total,'confirmed_resolutions':resolved,'declined':declined,'opted_out':opted,'unresolved':total-resolved-declined-opted,'assumed_cost_per_contact_INR':1,'illustrative_cost_per_resolution_INR':round(total/resolved,2) if resolved else None,'note':'Illustrative messaging-only cost; excludes labor, hosting, model and actual delivery outcomes.'},indent=2))
if __name__=='__main__': main()
