import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(__file__),".."))
from diskpeek import scan,fmt
def test_scan(tmp_path):
    (tmp_path/"a.txt").write_bytes(b"x"*10)
    (tmp_path/"b.txt").write_bytes(b"x"*100)
    r=scan(str(tmp_path))
    assert r[0][0]==100 and r[1][0]==10
def test_fmt(): assert fmt(512)=="512.0B"
