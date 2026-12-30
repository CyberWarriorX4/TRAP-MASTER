"""Private service layer. Only the authenticated host supplies account IDs.
The game never writes provider events or holds billing credentials.
"""
import sqlite3
from contextlib import closing
from time import time
from dataclasses import dataclass

TERM = 60*86400
SKU = 'ad_free_60d'

@dataclass(frozen=True)
class Receipt:
    account: str
    reference: str
    status: str
    paid_at: int
    amount_minor: int = 5000
    currency: str = 'MYR'
    sku: str = SKU

class Ledger:
    def __init__(self, path, verify, clock=time):
        self.path, self.verify, self.clock = path, verify, clock
        with closing(sqlite3.connect(path)) as db:
            db.execute("""CREATE TABLE IF NOT EXISTS passes(
             reference TEXT PRIMARY KEY, account TEXT NOT NULL,
             status TEXT NOT NULL, started INTEGER NOT NULL,
             expires INTEGER NOT NULL, renew INTEGER DEFAULT 0,
             cancelled INTEGER DEFAULT 0)""")
            db.execute('CREATE INDEX IF NOT EXISTS owner ON passes(account,expires)')

    def activate(self, account, ref):
        # verify() must fetch a settled transaction using the provider's
        # server SDK, product, merchant environment and account binding.
        if not account or not ref:
            raise ValueError('Missing identity')
        r = self.verify(ref)
        now = int(self.clock())
        if (not r or r.account != account or r.reference != ref or
            r.status != 'settled' or r.amount_minor != 5000 or
            r.currency != 'MYR' or r.sku != SKU or not 0 < r.paid_at <= now):
            raise ValueError('Payment not verified')
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute('BEGIN IMMEDIATE')
            previous = db.execute('SELECT account FROM passes WHERE reference=?',(ref,)).fetchone()
            if previous and previous[0]!=account:
                raise ValueError('Reference already bound')
            if not previous:
                if db.execute("SELECT 1 FROM passes WHERE account=? AND status='active' AND expires>?",(account,now)).fetchone():
                    raise ValueError('Pass already active')
                db.execute("INSERT INTO passes(reference,account,status,started,expires) VALUES(?,?,'active',?,?)",
                           (ref,account,r.paid_at,r.paid_at+TERM))
        return self.restore(account)

    def restore(self, account):
        now=int(self.clock())
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE passes SET status='expired' WHERE expires<=? AND account=? AND status='active'", (now,account))
            row=db.execute('SELECT status,started,expires,renew,cancelled FROM passes WHERE account=? ORDER BY expires DESC LIMIT 1',(account,)).fetchone()
        if not row:
            return None
        status,start,end,renew,cancelled=row
        return dict(status=status,verified=status=='active',start=start*1000,
                    expires=end*1000,renew=bool(renew),cancelled=bool(cancelled))

    def cancel(self, account):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("UPDATE passes SET cancelled=1,renew=0 WHERE account=? AND status='active'",(account,))
        return self.restore(account)

    def reconcile(self, ref):
        r=self.verify(ref)
        if r and r.reference==ref and r.status in ('refunded','revoked'):
            with closing(sqlite3.connect(self.path)) as db, db:
                db.execute("UPDATE passes SET status='revoked',renew=0 WHERE account=? AND reference=?",(r.account,ref))
