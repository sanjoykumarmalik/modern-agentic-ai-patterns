import unittest,sqlite3,itertools,tempfile,subprocess,sys
from pathlib import Path
from main import init,advance,recover,simulate
class Tests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:")
        init(self.db)
        self.addCleanup(self.db.close)
    def first(self):
        advance(self.db,"R7","D4",0,"R7/D4/identity")
    def check(self):
        return recover(self.db,"R7","D4",True,True)
    def test_matrix(self):
        for n,f,s,a,l in itertools.product([1,2,3],["none","gap","lost_ack"],["D4","D5"],[True,False],[True,False]):
            k=n-int(f=="gap")
            expected=("deny" if not a else "revalidate" if s=="D5" else
                      ["identity","inspection","totals","review_draft" if l else "ask_channel"][k])
            self.assertEqual(simulate([n,f,s,a,l]),{"next":expected})
    def test_stale(self):
        self.first()
        with self.assertRaises(ValueError):self.first()
        self.assertEqual(self.check(),"inspection")
    def test_receipt(self):
        with self.assertRaises(ValueError):advance(self.db,"R7","D4",0,"R8/D4/identity")
    def test_gap(self):
        with self.db:self.db.execute("UPDATE head SET cursor=2")
        self.assertEqual(self.check(),"review")
    def test_schema(self):
        with self.db:self.db.execute("UPDATE head SET schema_id=9")
        self.assertEqual(self.check(),"review")
    def test_corrupt(self):
        self.first()
        with self.db:self.db.execute("UPDATE evidence SET receipt='bad'")
        self.assertEqual(self.check(),"review")
    def test_absent(self):
        self.assertEqual(recover(self.db,"R8","D4",True,True),"review")
    def test_invalid(self):
        with self.assertRaises(ValueError):simulate([4,"none","D4",True,True])
    def test_kill(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"db"
            db=sqlite3.connect(path);init(db);db.close()
            code="""import sqlite3,os,sys
db=sqlite3.connect(sys.argv[1])
db.execute('UPDATE head SET cursor=1')
os._exit(17)"""
            self.assertEqual(subprocess.run([sys.executable,"-c",code,str(path)]).returncode,17)
            db=sqlite3.connect(path)
            try:self.assertEqual(recover(db,"R7","D4",True,True),"identity")
            finally:db.close()
