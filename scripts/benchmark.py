import os, tempfile, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sqlalchemy import text
from app import create_app
from app.db import db as _db, Item
_t = tempfile.mkdtemp(prefix="bench-")
app = create_app(f"sqlite:///{os.path.join(_t,'b.db')}")
with app.app_context():
    with _db.engine.begin() as c:
        for s in range(1,50001,1000):
            c.execute(Item.__table__.insert(), [{"key": "x"} for i in range(s,s+1000)])
    def tq(sql, n=50):
        import time, statistics
        s=[]
        with _db.engine.connect() as c:
            for _ in range(n):
                t=time.perf_counter(); c.execute(text(sql)).fetchall(); s.append((time.perf_counter()-t)*1000)
        return statistics.median(s)
    old = tq("SELECT * FROM resources")
    new = tq("SELECT * FROM resources ORDER BY id DESC LIMIT 20")

print("rows in table: 50000")
print("rounds per query: 50 (median reported)")
print("upstream unbounded SELECT * : %.3f ms" % old)
print("fork paginated LIMIT 20 : %.3f ms" % new)
print("speedup : %.2fx" % (old/new))
print("note: local SQLite disk file; numbers are from this run only.")
