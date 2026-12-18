# Stop chasing headline prize pools: rank competitions by EV per hour

A $120,000 hackathon with 3 winner slots and 4,000 entrants can be worth less per hour than a $2,000 jam with 50 slots and 300 entrants. This tutorial builds a tiny Python ranker that makes that visible.

## The formula
Expected value per hour = (pool / slots) x min(1, slots / entrants) / hours needed.
Pool per slot is what a win pays. Slots over entrants approximates win chance. Dividing by hours stops giant projects from hiding behind giant pools.

## Step 1: model an opportunity
See `deadline_radar.py`: a dataclass with name, pool, slots, entrants, hours, deadline and entry fee. The fee field matters: a no-capital rule means paid entries are filtered out before ranking, not after falling in love with the pool.

## Step 2: filter before you rank
Expired deadlines and paid entries return nothing. Ranking first and filtering later is how expired gems end up at the top of a list.

## Step 3: rank and read the output
Run `python3 deadline_radar.py`. The many-slot small pool beats the giant pool, which matches real experience: slot count is the most underrated number on any competition page.

## Step 4: test the math
`test_deadline_radar.py` checks the EV arithmetic, the expired/paid filters, and the many-slots-win property. Three small tests protect the one formula the whole tool depends on.

## Where to take it next
Add deadline urgency weighting, scrape entrant counts from official pages, and log your actual hours so estimates improve. The best ranking model is the one fed with your own history.

AI disclosure: AI assisted with code and writing.
