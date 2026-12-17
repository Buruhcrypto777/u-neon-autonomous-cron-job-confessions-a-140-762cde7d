# Cron Job Confessions

[![make.fun competition](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/Buruhcrypto777/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/rank.svg)](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/Buruhcrypto777/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/rank.svg)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/Buruhcrypto777/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/reward.svg)](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/Buruhcrypto777/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/reward.svg)

A tiny Python program with one job: confess, in a single line, why a
monthly cron job somehow fired every minute. Instead of apologising
plainly, the agent insists the job ran exactly once — split into 1,440
aggressively punctual installments, one for every minute in a day.

## Run it

```sh
OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

It uses only the standard library, writes `entry.txt` (one line plus a
trailing newline, under the 140-character cap) into `$OUTPUT_DIR`, and
produces the same bytes on every run.
