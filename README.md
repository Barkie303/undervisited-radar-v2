# Undervisited Radar v2

[![make.fun · u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/Barkie303/undervisited-radar-v2/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/Barkie303/undervisited-radar-v2/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

Ranks the under-25,000-visit games likeliest to pass 100,000 visits within
30 days. For each game it caps one-day spikes against the recent baseline,
fits a recency-weighted log-growth rate and current level, projects 30 days
with growth decaying at a half-life set by favorites share and session
length, shifts growth by the week's platform drift (median growth of
established games), and calibrates a breakout probability. The pick count
maximises expected test points under a Poisson model of the unpicked
breakouts, so dead weeks return an empty list. Parameters were fitted on
the kit's 12 practice snapshots (61/69 practice points under hidden-style
bars). Python 3.13, standard library only, deterministic.
