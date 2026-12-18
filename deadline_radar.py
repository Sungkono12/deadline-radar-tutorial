"""Deadline Radar: rank free competitions by expected value per hour.

Tutorial project for the StackUp December Coding Challenge.
Score = prize_pool * slots / (entrants * hours_needed), with a hard
deadline filter. Pure standard library, fully tested.
"""
from dataclasses import dataclass
from datetime import datetime, timezone

@dataclass
class Opportunity:
    name: str; pool_usd: float; slots: int; entrants: int
    hours: float; deadline: datetime; entry_fee_usd: float = 0.0
    def ev_per_hour(self):
        if self.entrants <= 0 or self.hours <= 0: return 0.0
        win_chance = min(1.0, self.slots / self.entrants)
        return self.pool_usd / max(1, self.slots) * win_chance / self.hours

def rank(opps, now=None, max_fee=0.0):
    now = now or datetime.now(timezone.utc)
    live = [o for o in opps if o.deadline > now and o.entry_fee_usd <= max_fee]
    return sorted(live, key=lambda o: o.ev_per_hour(), reverse=True)

def demo():
    from datetime import timedelta
    now = datetime.now(timezone.utc)
    opps = [
        Opportunity("Big pool, few slots", 120000, 3, 4000, 40, now + timedelta(days=5)),
        Opportunity("Small pool, many slots", 2000, 50, 300, 3, now + timedelta(days=2)),
        Opportunity("Expired gem", 5000, 10, 50, 2, now - timedelta(days=1)),
        Opportunity("Paid entry trap", 10000, 10, 100, 5, now + timedelta(days=3), 25),
    ]
    for o in rank(opps, now):
        print(f"{o.name:28s} EV/hour ${o.ev_per_hour():8.2f}  slots {o.slots}")

if __name__ == "__main__":
    demo()
