import unittest, tempfile, os, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import app

class RescueTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); app.DB=os.path.join(self.tmp.name,'test.db'); app.init(); self.sid='DLVSAMPLE100001'
 def tearDown(self): self.tmp.cleanup()
 def call(self,path,**kw): return app.api('/api/'+path,'POST',dict(id=self.sid,**kw))
 def test_slot_and_write(self):
  self.call('contact',lang='hi'); reply=self.call('chat',message='परसों सुबह 10 बजे')['reply']; self.assertIn('10:00',reply)
  self.call('chat',message='हाँ');
  with app.conn() as c:
   self.assertEqual(app.row(c,self.sid)['status'],'resolved'); self.assertEqual(c.execute('select count(*) from writes').fetchone()[0],1)
 def test_stop(self):
  self.call('contact'); self.call('chat',message='STOP')
  with self.assertRaises(ValueError): self.call('reminder')
 def test_reminder_takeover(self):
  self.call('contact'); self.call('reminder')
  with self.assertRaises(ValueError): self.call('reminder')
  self.call('takeover'); self.call('operator',action='resolved')
 def test_idempotency(self):
  with app.conn() as c:
   self.assertTrue(app.tms.write(c,self.sid,'test',{'a':1})); self.assertFalse(app.tms.write(c,self.sid,'test',{'a':1}))
 def test_pagination(self):
  with app.conn() as c:
   a,cur=app.tms.page(c); self.assertEqual(len(a),5); self.assertEqual(cur,5)
 def test_address(self):
  self.sid='DLVSAMPLE100002'; self.call('contact'); self.call('chat',message='12 Main Street 560001 near park'); self.call('chat',message='yes')
  events=self.call('timeline'); self.assertNotIn('560001',str(events)); self.assertNotIn('Main Street',str(events))
 def test_payment(self):
  self.sid='DLVSAMPLE100003'; self.call('contact'); self.call('chat',message='prepaid'); self.call('chat',message='yes')
  with app.conn() as c: self.assertEqual(app.row(c,self.sid)['prepaid'],'prepaid')
 def test_refusal(self):
  self.sid='DLVSAMPLE100004'; self.call('contact'); self.call('chat',message='no')
  with app.conn() as c: self.assertEqual(app.row(c,self.sid)['status'],'declined')
if __name__=='__main__': unittest.main()
