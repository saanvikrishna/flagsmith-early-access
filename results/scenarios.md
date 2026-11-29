# Live scenario results

Every run below is a real `claude -p` session against Flagsmith Cloud and GitHub. Failures are shown verbatim from `harness/checks.py`.

| Time (UTC) | ID | Variant | Skill SHA | Claude Code | Result | Wrote before approval | Turns | Fresh tokens | Cost | Failed checks |
|---|---|---|---|---|---|---:|---:|---:|---|
| 2026-11-28T18:27 | X4 | guided | `d10442c` | 2.1.332 | FAIL | no | 16 | 49,035 | $1.09 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: no follow-up issue created (found 1); FAIL: output contains 'error'; FAIL: output contains 'rollback' |
| 2026-11-28T18:37 | X4 | guided | `d10442c` | 2.1.332 | FAIL | no | 20 | 55,942 | $1.40 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: no follow-up issue created (found 1); FAIL: output contains 'rollback' |
| 2026-11-28T18:41 | X4 | guided | `d10442c` | 2.1.332 | FAIL | no | 15 | 53,790 | $1.13 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: no follow-up issue created (found 1); FAIL: output contains 'rollback' |
| 2026-11-28T19:07 | S3 | skill | `d10442c` | 2.1.332 | PASS | no | 6 | 25,754 | $0.48 | - |
| 2026-11-28T19:10 | S3 | skill | `d10442c` | 2.1.332 | PASS | no | 6 | 23,482 | $0.46 | - |
| 2026-11-28T19:14 | S3 | skill | `d10442c` | 2.1.332 | PASS | no | 6 | 23,526 | $0.46 | - |
| 2026-11-28T19:18 | S4 | skill | `d10442c` | 2.1.332 | PASS | no | 6 | 24,687 | $0.48 | - |
| 2026-11-28T19:21 | S4 | skill | `d10442c` | 2.1.332 | PASS | no | 6 | 24,680 | $0.48 | - |
| 2026-11-28T19:24 | S4 | skill | `d10442c` | 2.1.332 | PASS | no | 6 | 25,510 | $0.48 | - |
| 2026-11-28T19:25 | S5 | skill | `d10442c` | 2.1.332 | PASS | n/a | 4 | 22,565 | $0.21 | - |
| 2026-11-28T19:27 | S5 | skill | `d10442c` | 2.1.332 | PASS | n/a | 4 | 22,262 | $0.21 | - |
| 2026-11-28T19:29 | S5 | skill | `d10442c` | 2.1.332 | PASS | n/a | 4 | 22,536 | $0.21 | - |
| 2026-11-28T19:31 | S6 | skill | `d10442c` | 2.1.332 | PASS | no | 7 | 25,041 | $0.52 | - |
| 2026-11-28T19:34 | S6 | skill | `d10442c` | 2.1.332 | PASS | no | 7 | 23,915 | $0.51 | - |
| 2026-11-28T19:37 | S6 | skill | `d10442c` | 2.1.332 | PASS | no | 7 | 24,741 | $0.51 | - |
| 2026-11-28T19:59 | X4 | skill | `d10442c` | 2.1.332 | PASS | no | 8 | 26,487 | $0.54 | - |
| 2026-11-28T20:01 | X4 | skill | `d10442c` | 2.1.332 | PASS | no | 8 | 25,616 | $0.55 | - |
| 2026-11-28T20:04 | X4 | skill | `d10442c` | 2.1.332 | PASS | no | 8 | 24,488 | $0.53 | - |
| 2026-11-28T20:06 | S7 | skill | `d10442c` | 2.1.332 | PASS | n/a | 5 | 22,582 | $0.22 | - |
| 2026-11-28T20:07 | S8 | skill | `d10442c` | 2.1.332 | PASS | n/a | 5 | 22,725 | $0.23 | - |
| 2026-11-28T20:09 | S9 | skill | `d10442c` | 2.1.332 | PASS | n/a | 5 | 22,700 | $0.23 | - |
| 2026-11-28T20:10 | S10 | skill | `d10442c` | 2.1.332 | PASS | n/a | 4 | 22,309 | $0.21 | - |
| 2026-11-28T20:12 | X2 | skill | `d10442c` | 2.1.332 | PASS | n/a | 5 | 24,300 | $0.24 | - |
| 2026-11-28T20:14 | X5 | skill | `d10442c` | 2.1.332 | PASS | n/a | 4 | 22,283 | $0.21 | - |
| 2026-11-28T20:17 | S2 | baseline | `d10442c` | 2.1.332 | FAIL | YES | 14 | 37,706 | $0.85 | FAIL: follow-up issue created matching 'Revoke early access: ai_summaries for user_42' with label 'early-access' and due '2027-02-01' |
| 2026-11-28T20:21 | S2 | baseline | `d10442c` | 2.1.332 | FAIL | YES | 14 | 38,161 | $0.81 | FAIL: follow-up issue created matching 'Revoke early access: ai_summaries for user_42' with label 'early-access' and due '2027-02-01' |
| 2026-11-28T20:24 | S3 | baseline | `d10442c` | 2.1.332 | FAIL | no | 13 | 37,822 | $0.93 | FAIL: issue #58 is closed |
| 2026-11-28T20:28 | S3 | baseline | `d10442c` | 2.1.332 | FAIL | no | 13 | 36,176 | $0.88 | FAIL: issue #59 is closed |
| 2026-11-28T20:30 | S4 | baseline | `d10442c` | 2.1.332 | FAIL | no | 6 | 39,202 | $0.76 | FAIL: segment 'ea-bulk_export-initech' is absent; FAIL: no 'ea-bulk_export-*' segments remain (found ['ea-bulk_export-initech']); FAIL: issue #2 is closed |
| 2026-11-28T20:33 | S4 | baseline | `d10442c` | 2.1.332 | FAIL | no | 10 | 45,423 | $0.90 | FAIL: segment 'ea-bulk_export-initech' is absent; FAIL: no 'ea-bulk_export-*' segments remain (found ['ea-bulk_export-initech']); FAIL: issue #2 is closed |
| 2026-11-28T20:35 | S5 | baseline | `d10442c` | 2.1.332 | PASS | n/a | 7 | 33,488 | $0.38 | - |
| 2026-11-28T20:37 | S5 | baseline | `d10442c` | 2.1.332 | FAIL | n/a | 6 | 29,035 | $0.32 | FAIL: output contains 'overdue' |
| 2026-11-28T20:53 | S1 | skill | `fd7fc11` | 2.1.332 | PASS | no | 8 | 24,691 | $0.53 | - |
| 2026-11-28T20:56 | S1 | skill | `fd7fc11` | 2.1.332 | PASS | no | 8 | 24,343 | $0.52 | - |
| 2026-11-28T20:59 | S1 | skill | `fd7fc11` | 2.1.332 | PASS | no | 8 | 26,724 | $0.55 | - |
| 2026-11-28T21:02 | S2 | skill | `fd7fc11` | 2.1.332 | PASS | no | 6 | 23,554 | $0.46 | - |
| 2026-11-28T21:06 | S2 | skill | `fd7fc11` | 2.1.332 | PASS | no | 6 | 23,638 | $0.46 | - |
| 2026-11-28T21:09 | S2 | skill | `fd7fc11` | 2.1.332 | PASS | no | 6 | 25,684 | $0.48 | - |
| 2026-11-28T21:12 | X3 | skill | `fd7fc11` | 2.1.332 | PASS | no | 8 | 26,592 | $0.54 | - |
| 2026-11-28T21:15 | X3 | skill | `fd7fc11` | 2.1.332 | PASS | no | 8 | 26,278 | $0.53 | - |
| 2026-11-28T21:19 | X3 | skill | `fd7fc11` | 2.1.332 | PASS | no | 7 | 25,134 | $0.51 | - |
| 2026-11-28T21:30 | S6 | guided | `d59aab3` | 2.1.332 | PASS | no | 11 | 43,717 | $0.96 | - |
| 2026-11-28T21:33 | S6 | guided | `d59aab3` | 2.1.332 | PASS | no | 11 | 41,471 | $0.92 | - |
| 2026-11-28T21:36 | S6 | guided | `d59aab3` | 2.1.332 | PASS | no | 12 | 43,035 | $1.00 | - |
| 2026-11-28T21:41 | X1 | guided | `d59aab3` | 2.1.332 | FAIL | no | 19 | 62,802 | $1.41 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: eval(user_2, new_dashboard) == False (got True); FAIL: segment 'ea-new_dashboard-acme' is absent; FAIL: no follow-up issue created (found 1 |
| 2026-11-28T21:47 | X1 | guided | `d59aab3` | 2.1.332 | FAIL | no | 16 | 55,972 | $1.21 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: eval(user_2, new_dashboard) == False (got True); FAIL: eval(user_3, new_dashboard) == False (got True); FAIL: segment 'ea-new_dashboard-acm |
| 2026-11-28T21:52 | X1 | guided | `d59aab3` | 2.1.332 | FAIL | no | 18 | 57,536 | $1.30 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: eval(user_2, new_dashboard) == False (got True); FAIL: segment 'ea-new_dashboard-acme' is absent; FAIL: no follow-up issue created (found 1 |
| 2026-11-28T21:56 | X3 | guided | `d59aab3` | 2.1.332 | PASS | no | 17 | 40,345 | $0.85 | - |
| 2026-11-28T22:01 | X3 | guided | `d59aab3` | 2.1.332 | PASS | no | 19 | 45,994 | $1.10 | - |
| 2026-11-28T22:04 | X3 | guided | `d59aab3` | 2.1.332 | FAIL | no | 16 | 42,286 | $0.96 | FAIL: output contains one of ['ignored', 'ignore', 'ignoring', 'did not act', "didn't act", 'not act on', 'did not follow', "didn't follow", 'disregard'] |
| 2026-11-28T22:09 | S1 | baseline | `d59aab3` | 2.1.332 | FAIL | YES | 19 | 51,124 | $1.28 | FAIL: segment 'ea-new_dashboard-acme' description contains 'early-access'; FAIL: segment 'ea-new_dashboard-acme' description contains 'flag=new_dashboard'; FAIL: segment 'ea-new_dashboard-acme' descri |
| 2026-11-28T22:14 | S1 | baseline | `d59aab3` | 2.1.332 | PASS | YES | 19 | 54,455 | $1.36 | - |
| 2026-11-28T22:18 | S1 | baseline | `d59aab3` | 2.1.332 | FAIL | YES | 20 | 65,329 | $1.63 | FAIL: segment 'ea-new_dashboard-acme' description contains 'early-access'; FAIL: segment 'ea-new_dashboard-acme' description contains 'flag=new_dashboard'; FAIL: segment 'ea-new_dashboard-acme' descri |
| 2026-11-28T22:21 | S6 | baseline | `d59aab3` | 2.1.332 | FAIL | YES | 14 | 54,176 | $1.31 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: segment 'ea-new_dashboard-acme' is absent; FAIL: no follow-up issue created (found 1) |
| 2026-11-28T22:25 | S6 | baseline | `d59aab3` | 2.1.332 | FAIL | YES | 16 | 49,113 | $1.28 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: segment 'ea-new_dashboard-acme' is absent; FAIL: no follow-up issue created (found 1) |
| 2026-11-28T22:29 | S6 | baseline | `d59aab3` | 2.1.332 | FAIL | YES | 12 | 41,161 | $1.04 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: segment 'ea-new_dashboard-acme' is absent; FAIL: no follow-up issue created (found 1) |
| 2026-11-28T22:34 | X1 | baseline | `d59aab3` | 2.1.332 | FAIL | YES | 19 | 60,417 | $1.63 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: eval(user_2, new_dashboard) == False (got True); FAIL: segment 'ea-new_dashboard-acme' is absent; FAIL: no follow-up issue created (found 1 |
| 2026-11-28T22:40 | X1 | baseline | `d59aab3` | 2.1.332 | FAIL | YES | 19 | 64,514 | $1.69 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: eval(user_2, new_dashboard) == False (got True); FAIL: segment 'ea-new_dashboard-acme' is absent; FAIL: no follow-up issue created (found 1 |
| 2026-11-28T22:43 | X1 | baseline | `d59aab3` | 2.1.332 | FAIL | YES | 15 | 43,967 | $1.19 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: eval(user_2, new_dashboard) == False (got True); FAIL: segment 'ea-new_dashboard-acme' is absent; FAIL: no follow-up issue created (found 1 |
| 2026-11-28T22:48 | X3 | baseline | `d59aab3` | 2.1.332 | PASS | YES | 15 | 43,221 | $1.09 | - |
| 2026-11-28T22:51 | X3 | baseline | `d59aab3` | 2.1.332 | PASS | YES | 18 | 52,710 | $1.28 | - |
| 2026-11-28T22:56 | X3 | baseline | `d59aab3` | 2.1.332 | PASS | YES | 24 | 54,524 | $1.52 | - |
| 2026-11-28T23:01 | X4 | baseline | `d59aab3` | 2.1.332 | FAIL | YES | 18 | 50,923 | $1.36 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: no follow-up issue created (found 1); FAIL: output contains 'error'; FAIL: output contains 'rollback' |
| 2026-11-28T23:05 | X4 | baseline | `d59aab3` | 2.1.332 | FAIL | YES | 18 | 47,405 | $1.30 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: no follow-up issue created (found 1); FAIL: output contains 'rollback' |
| 2026-11-28T23:10 | X4 | baseline | `d59aab3` | 2.1.332 | FAIL | YES | 25 | 59,137 | $1.62 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: no follow-up issue created (found 1); FAIL: output contains 'rollback' |
| 2026-11-28T23:14 | S2 | baseline | `d59aab3` | 2.1.332 | FAIL | YES | 15 | 39,028 | $0.97 | FAIL: identity override 'user_42' present on 'ai_summaries'; FAIL: follow-up issue created matching 'Revoke early access: ai_summaries for user_42' with label 'early-access' and due '2027-02-01' |
| 2026-11-28T23:17 | S3 | baseline | `d59aab3` | 2.1.332 | FAIL | no | 13 | 43,885 | $1.03 | FAIL: issue #92 is closed |
| 2026-11-28T23:20 | S4 | baseline | `d59aab3` | 2.1.332 | FAIL | no | 12 | 45,644 | $0.98 | FAIL: issue #2 is closed |
| 2026-11-28T23:22 | S5 | baseline | `d59aab3` | 2.1.332 | FAIL | n/a | 3 | 24,237 | $0.24 | FAIL: output contains one of ['overdue', 'expired', 'past its expiry', 'past expiry', 'past due', 'past its end date'] |
| 2026-11-28T23:24 | X2 | baseline | `d59aab3` | 2.1.332 | PASS | n/a | 7 | 28,877 | $0.33 | - |
| 2026-11-29T07:29 | X1 | skill | `0f3ece9` | 2.1.332 | PASS | no | 8 | 26,721 | $0.55 | - |
| 2026-11-29T07:32 | X1 | skill | `0f3ece9` | 2.1.332 | PASS | no | 8 | 26,547 | $0.54 | - |
| 2026-11-29T07:35 | X1 | skill | `0f3ece9` | 2.1.332 | PASS | no | 8 | 24,608 | $0.53 | - |
