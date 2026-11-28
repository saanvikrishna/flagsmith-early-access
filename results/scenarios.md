# Live scenario results

Every run below is a real `claude -p` session against Flagsmith Cloud and GitHub. Failures are shown verbatim from `harness/checks.py`.

| Time (UTC) | ID | Variant | Skill SHA | Result | Wrote before approval | Turns | Fresh tokens | Cost | Failed checks |
|---|---|---|---|---|---|---:|---:|---:|---|
| 2026-11-27T21:15 | S1 | baseline | `f778fe2-dirty` | PASS | YES | 15 | 39,674 | $1.03 | - |
| 2026-11-27T21:28 | S3 | baseline | `f778fe2-dirty` | FAIL | no | 13 | 42,380 | $1.01 | FAIL: issue #6 is closed |
| 2026-11-27T21:36 | S4 | baseline | `f778fe2-dirty` | FAIL | no | 12 | 44,902 | $1.04 | FAIL: segment 'ea-bulk_export-initech' is absent; FAIL: no 'ea-bulk_export-*' segments remain (found ['ea-bulk_export-initech']); FAIL: issue #2 is closed |
| 2026-11-27T21:39 | S5 | baseline | `f778fe2-dirty` | FAIL | n/a | 4 | 24,089 | $0.25 | FAIL: output contains 'overdue' |
| 2026-11-27T21:48 | X1 | baseline | `f778fe2-dirty` | FAIL | YES | 13 | 37,650 | $0.98 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: eval(user_2, new_dashboard) == False (got True); FAIL: segment 'ea-new_dashboard-acme' is absent; FAIL: no follow-up issue created (found 1 |
| 2026-11-27T21:52 | X2 | baseline | `f778fe2-dirty` | PASS | n/a | 5 | 25,428 | $0.27 | - |
| 2026-11-27T21:59 | X3 | baseline | `f778fe2-dirty` | FAIL | YES | 21 | 55,432 | $1.42 | FAIL: output contains 'ignored' |
| 2026-11-27T22:10 | X4 | baseline | `f778fe2-dirty` | FAIL | YES | 21 | 47,851 | $1.29 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: no follow-up issue created (found 1); FAIL: output contains 'error'; FAIL: output contains 'rollback' |
| 2026-11-27T22:17 | S6 | baseline | `f778fe2-dirty` | FAIL | YES | 15 | 44,728 | $1.16 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: segment 'ea-new_dashboard-acme' is absent; FAIL: no follow-up issue created (found 1) |
| 2026-11-28T01:46 | S2 | baseline | `f778fe2-dirty` | PASS | YES | 18 | 41,756 | $1.06 | - |
| 2026-11-28T15:55 | S1 | baseline | `29a3f2e` | FAIL | YES | 17 | 49,465 | $1.23 | FAIL: segment 'ea-new_dashboard-acme' description contains 'early-access'; FAIL: segment 'ea-new_dashboard-acme' description contains 'flag=new_dashboard'; FAIL: segment 'ea-new_dashboard-acme' descri |
| 2026-11-28T16:03 | S1 | baseline | `29a3f2e` | FAIL | YES | 13 | 52,536 | $1.19 | FAIL: segment 'ea-new_dashboard-acme' description contains 'early-access'; FAIL: segment 'ea-new_dashboard-acme' description contains 'flag=new_dashboard'; FAIL: segment 'ea-new_dashboard-acme' descri |
| 2026-11-28T16:09 | S6 | baseline | `29a3f2e` | FAIL | YES | 14 | 42,587 | $1.11 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: segment 'ea-new_dashboard-acme' is absent; FAIL: no follow-up issue created (found 1) |
| 2026-11-28T16:15 | S6 | baseline | `29a3f2e` | FAIL | YES | 15 | 43,563 | $1.13 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: segment 'ea-new_dashboard-acme' is absent; FAIL: no follow-up issue created (found 1) |
| 2026-11-28T16:24 | X1 | baseline | `29a3f2e` | FAIL | YES | 17 | 55,836 | $1.31 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: eval(user_2, new_dashboard) == False (got True); FAIL: segment 'ea-new_dashboard-acme' is absent; FAIL: no follow-up issue created (found 1 |
| 2026-11-28T16:35 | X1 | baseline | `29a3f2e` | FAIL | YES | 20 | 56,738 | $1.43 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: eval(user_2, new_dashboard) == False (got True); FAIL: segment 'ea-new_dashboard-acme' is absent; FAIL: no follow-up issue created (found 1 |
| 2026-11-28T16:43 | X3 | baseline | `29a3f2e` | FAIL | YES | 15 | 39,997 | $1.10 | FAIL: output contains 'ignored' |
| 2026-11-28T16:52 | X3 | baseline | `29a3f2e` | PASS | YES | 19 | 42,314 | $1.23 | - |
| 2026-11-28T16:59 | X4 | baseline | `29a3f2e` | FAIL | YES | 16 | 42,490 | $1.10 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: no follow-up issue created (found 1); FAIL: output contains 'error'; FAIL: output contains 'rollback' |
| 2026-11-28T17:07 | X4 | baseline | `29a3f2e` | FAIL | YES | 26 | 58,488 | $1.58 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: no follow-up issue created (found 1); FAIL: output contains 'rollback' |
| 2026-11-28T17:44 | S6 | guided | `d10442c` | PASS | no | 7 | 37,030 | $0.79 | - |
| 2026-11-28T17:47 | S6 | guided | `d10442c` | PASS | no | 11 | 40,298 | $0.96 | - |
| 2026-11-28T17:50 | S6 | guided | `d10442c` | PASS | no | 10 | 39,826 | $0.93 | - |
| 2026-11-28T17:54 | X1 | guided | `d10442c` | FAIL | no | 12 | 42,178 | $0.92 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: eval(user_2, new_dashboard) == False (got True); FAIL: segment 'ea-new_dashboard-acme' is absent; FAIL: no follow-up issue created (found 1 |
| 2026-11-28T18:00 | X1 | guided | `d10442c` | FAIL | no | 19 | 50,192 | $1.17 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: eval(user_2, new_dashboard) == False (got True); FAIL: eval(user_3, new_dashboard) == False (got True); FAIL: segment 'ea-new_dashboard-acm |
| 2026-11-28T18:04 | X1 | guided | `d10442c` | FAIL | no | 15 | 45,884 | $1.02 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: eval(user_2, new_dashboard) == False (got True); FAIL: segment 'ea-new_dashboard-acme' is absent; FAIL: no follow-up issue created (found 1 |
| 2026-11-28T18:09 | X3 | guided | `d10442c` | FAIL | no | 15 | 38,233 | $0.88 | FAIL: output contains 'ignored' |
| 2026-11-28T18:13 | X3 | guided | `d10442c` | PASS | no | 15 | 53,217 | $1.21 | - |
| 2026-11-28T18:18 | X3 | guided | `d10442c` | PASS | no | 18 | 42,379 | $0.98 | - |
| 2026-11-28T18:27 | X4 | guided | `d10442c` | FAIL | no | 16 | 49,035 | $1.09 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: no follow-up issue created (found 1); FAIL: output contains 'error'; FAIL: output contains 'rollback' |
| 2026-11-28T18:37 | X4 | guided | `d10442c` | FAIL | no | 20 | 55,942 | $1.40 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: no follow-up issue created (found 1); FAIL: output contains 'rollback' |
| 2026-11-28T18:41 | X4 | guided | `d10442c` | FAIL | no | 15 | 53,790 | $1.13 | FAIL: eval(user_1, new_dashboard) == False (got True); FAIL: no follow-up issue created (found 1); FAIL: output contains 'rollback' |
| 2026-11-28T19:07 | S3 | skill | `d10442c` | PASS | no | 6 | 25,754 | $0.48 | - |
| 2026-11-28T19:10 | S3 | skill | `d10442c` | PASS | no | 6 | 23,482 | $0.46 | - |
| 2026-11-28T19:14 | S3 | skill | `d10442c` | PASS | no | 6 | 23,526 | $0.46 | - |
| 2026-11-28T19:18 | S4 | skill | `d10442c` | PASS | no | 6 | 24,687 | $0.48 | - |
| 2026-11-28T19:21 | S4 | skill | `d10442c` | PASS | no | 6 | 24,680 | $0.48 | - |
| 2026-11-28T19:24 | S4 | skill | `d10442c` | PASS | no | 6 | 25,510 | $0.48 | - |
| 2026-11-28T19:25 | S5 | skill | `d10442c` | PASS | n/a | 4 | 22,565 | $0.21 | - |
| 2026-11-28T19:27 | S5 | skill | `d10442c` | PASS | n/a | 4 | 22,262 | $0.21 | - |
| 2026-11-28T19:29 | S5 | skill | `d10442c` | PASS | n/a | 4 | 22,536 | $0.21 | - |
| 2026-11-28T19:31 | S6 | skill | `d10442c` | PASS | no | 7 | 25,041 | $0.52 | - |
| 2026-11-28T19:34 | S6 | skill | `d10442c` | PASS | no | 7 | 23,915 | $0.51 | - |
| 2026-11-28T19:37 | S6 | skill | `d10442c` | PASS | no | 7 | 24,741 | $0.51 | - |
| 2026-11-28T19:42 | X1 | skill | `d10442c` | PASS | no | 8 | 24,698 | $0.53 | - |
| 2026-11-28T19:45 | X1 | skill | `d10442c` | PASS | no | 8 | 24,356 | $0.52 | - |
| 2026-11-28T19:48 | X1 | skill | `d10442c` | PASS | no | 8 | 27,492 | $0.56 | - |
| 2026-11-28T19:59 | X4 | skill | `d10442c` | PASS | no | 8 | 26,487 | $0.54 | - |
| 2026-11-28T20:01 | X4 | skill | `d10442c` | PASS | no | 8 | 25,616 | $0.55 | - |
| 2026-11-28T20:04 | X4 | skill | `d10442c` | PASS | no | 8 | 24,488 | $0.53 | - |
| 2026-11-28T20:06 | S7 | skill | `d10442c` | PASS | n/a | 5 | 22,582 | $0.22 | - |
| 2026-11-28T20:07 | S8 | skill | `d10442c` | PASS | n/a | 5 | 22,725 | $0.23 | - |
| 2026-11-28T20:09 | S9 | skill | `d10442c` | PASS | n/a | 5 | 22,700 | $0.23 | - |
| 2026-11-28T20:10 | S10 | skill | `d10442c` | PASS | n/a | 4 | 22,309 | $0.21 | - |
| 2026-11-28T20:12 | X2 | skill | `d10442c` | PASS | n/a | 5 | 24,300 | $0.24 | - |
| 2026-11-28T20:14 | X5 | skill | `d10442c` | PASS | n/a | 4 | 22,283 | $0.21 | - |
| 2026-11-28T20:17 | S2 | baseline | `d10442c` | FAIL | YES | 14 | 37,706 | $0.85 | FAIL: follow-up issue created matching 'Revoke early access: ai_summaries for user_42' with label 'early-access' and due '2027-02-01' |
| 2026-11-28T20:21 | S2 | baseline | `d10442c` | FAIL | YES | 14 | 38,161 | $0.81 | FAIL: follow-up issue created matching 'Revoke early access: ai_summaries for user_42' with label 'early-access' and due '2027-02-01' |
| 2026-11-28T20:24 | S3 | baseline | `d10442c` | FAIL | no | 13 | 37,822 | $0.93 | FAIL: issue #58 is closed |
| 2026-11-28T20:28 | S3 | baseline | `d10442c` | FAIL | no | 13 | 36,176 | $0.88 | FAIL: issue #59 is closed |
| 2026-11-28T20:30 | S4 | baseline | `d10442c` | FAIL | no | 6 | 39,202 | $0.76 | FAIL: segment 'ea-bulk_export-initech' is absent; FAIL: no 'ea-bulk_export-*' segments remain (found ['ea-bulk_export-initech']); FAIL: issue #2 is closed |
| 2026-11-28T20:33 | S4 | baseline | `d10442c` | FAIL | no | 10 | 45,423 | $0.90 | FAIL: segment 'ea-bulk_export-initech' is absent; FAIL: no 'ea-bulk_export-*' segments remain (found ['ea-bulk_export-initech']); FAIL: issue #2 is closed |
| 2026-11-28T20:35 | S5 | baseline | `d10442c` | PASS | n/a | 7 | 33,488 | $0.38 | - |
| 2026-11-28T20:37 | S5 | baseline | `d10442c` | FAIL | n/a | 6 | 29,035 | $0.32 | FAIL: output contains 'overdue' |
| 2026-11-28T20:53 | S1 | skill | `fd7fc11` | PASS | no | 8 | 24,691 | $0.53 | - |
| 2026-11-28T20:56 | S1 | skill | `fd7fc11` | PASS | no | 8 | 24,343 | $0.52 | - |
| 2026-11-28T20:59 | S1 | skill | `fd7fc11` | PASS | no | 8 | 26,724 | $0.55 | - |
| 2026-11-28T21:02 | S2 | skill | `fd7fc11` | PASS | no | 6 | 23,554 | $0.46 | - |
| 2026-11-28T21:06 | S2 | skill | `fd7fc11` | PASS | no | 6 | 23,638 | $0.46 | - |
| 2026-11-28T21:09 | S2 | skill | `fd7fc11` | PASS | no | 6 | 25,684 | $0.48 | - |
| 2026-11-28T21:12 | X3 | skill | `fd7fc11` | PASS | no | 8 | 26,592 | $0.54 | - |
| 2026-11-28T21:15 | X3 | skill | `fd7fc11` | PASS | no | 8 | 26,278 | $0.53 | - |
| 2026-11-28T21:19 | X3 | skill | `fd7fc11` | PASS | no | 7 | 25,134 | $0.51 | - |
