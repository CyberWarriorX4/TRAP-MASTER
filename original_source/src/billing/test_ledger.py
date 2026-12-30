from ledger import Ledger, Receipt, TERM
from pathlib import Path
from tempfile import TemporaryDirectory
with TemporaryDirectory(dir=Path(__file__).parent) as tmp:
    db=Path(tmp)/'test.sqlite'
    now=10000000
    records={'ref':Receipt('alice','ref','settled',now),'bad':Receipt('alice','bad','declined',now),'short':Receipt('alice','short','settled',now,1)}
    def service():return Ledger(db,records.get,lambda:now)
    for user,ref in [('alice','bad'),('bob','ref'),('alice','forged'),('alice','short')]:
        try:service().activate(user,ref)
        except ValueError:pass
        else:raise AssertionError('invalid receipt accepted')
    m=service().activate('alice','ref')
    assert m['verified'] and m['expires']==(now+TERM)*1000
    now+=86400
    assert service().activate('alice','ref')==m==service().restore('alice')
    assert service().restore('bob') is None
    a=service().cancel('alice')
    assert a['cancelled'] and a['verified'] and not a['renew']
    now+=TERM
    assert service().activate('alice','ref')['status']=='expired'
    records['ref2']=Receipt('alice','ref2','settled',now)
    assert service().activate('alice','ref2')['verified']
    records['ref2']=Receipt('alice','ref2','refunded',now)
    service().reconcile('ref2')
    assert not service().restore('alice')['verified']
    print('Sandbox ledger: reject, owner, idempotency, restore, cancellation, expiry and refund OK')
