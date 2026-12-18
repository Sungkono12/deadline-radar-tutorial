from datetime import datetime, timedelta, timezone
from deadline_radar import Opportunity, rank

NOW = datetime(2026, 12, 18, tzinfo=timezone.utc)
def opp(**kw):
    base = dict(name="x", pool_usd=1000, slots=10, entrants=100, hours=2,
                deadline=NOW + timedelta(days=1))
    return Opportunity(**{**base, **kw})

def test_many_slots_beat_big_pool():
    big = opp(name="big", pool_usd=120000, slots=3, entrants=4000, hours=40)
    many = opp(name="many", pool_usd=2000, slots=50, entrants=300, hours=3)
    assert rank([big, many], NOW)[0].name == "many"

def test_expired_and_paid_filtered():
    assert rank([opp(deadline=NOW - timedelta(hours=1))], NOW) == []
    assert rank([opp(entry_fee_usd=10)], NOW) == []

def test_ev_math():
    # $100/slot * 10% win chance / 2h = $5/h
    assert abs(opp().ev_per_hour() - 5.0) < 1e-9
