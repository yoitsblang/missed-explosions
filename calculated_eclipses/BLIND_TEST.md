# A blind test of the eclipse dates: they hold

**27 December 2026.** Both eclipse lists on this site ([calculated_eclipses](README.md) and [second_witness](../second_witness/README.md)) were made from ZTF pictures up to 21 October 2025 and from the TESS satellite. So the year after that is a free exam: the dates were calculated, but I had never compared them with anything.

**How.** ZTF compares every new picture with an old one. When a star has lost light, the telescope sends a public alert, usually within a day. I took the public pictures from 27 October 2025 to 27 October 2026 near the calculated dates and asked: was there an alert of missing light, and was at least half of the listed loss missing?

An alert can be absent although the star is dark. On 611 dark pictures of earlier years 49.8 % had an alert, and 87.8 % of the listed pictures were usable. So a dark star should be noticed on 43.7 % of the pictures. The rules and the way to measure this share were written down before the test year was opened.

| | calculated_eclipses | second_witness |
|---|---|---|
| Eclipses with a public picture near the date | 32 (30 stars) | 14 (9 stars) |
| Pictures (looks) near the dates | 136 | 24 |
| **Dark looks, seen** | **13** | **2** |
| **Dark looks, forecast** (95 % range) | **13.6** (8 to 20) | **2.2** (0 to 5) |
| Squared error, forecast / opponent who knows only how often the star is dark | 0.070 / 0.095 | 0.053 / 0.083 |
| Dark inside the calculated windows | 20 % of 65 looks | 18 % of 11 looks |
| Dark outside | 0.2 % of 6,177 looks | none of 2,196 looks |

**The number of dark looks is the calculated one, and inside the windows they are about 95 times more common than outside.** Twelve stars were caught in one more eclipse:

| Star (Gaia DR4) | Calculated middle (UT) | Error | Eclipse lasts | Looked at, hours from the middle | Loss listed / seen |
|---|---|---|---|---|---|
| 510272901092460416 | 28 Oct 2025, 04:36 | 33 h | 146 h | -23 (green) | 18 / 23 % |
| 2053745132089985536 | 3 Nov 2025, 11:59 | 12 h | 180 h | -57 (red), -56 (green) | 13 / 11, 19 / 21 % |
| 2169984676734118272 | 26 Nov 2025, 06:34 | 0.1 h | 11 h | -3.2 (red), -1.3 (green) | 13 / 11, 16 / 13 % |
| 389415274457975040 | 3 Dec 2025, 02:48 | 1.0 h | 7 h | -0.4 (red) | 14 / 20 % |
| 5663904425573462272 | 20 Jan 2026, 13:17 | 0.1 h | 14 h | -4.2 (green) | 35 / 22 % |
| 424105652291745664 | 24 Jan 2026, 18:18 | 19 h | 45 h | +33 (green) | 15 / 14 % |
| 5702891905305530368 | 1 Feb 2026, 06:21 | 0.1 h | 6 h | +0.6 (red) | 15 / 18 % |
| 4163496148049014144 (also a short eclipsing pair, so not sure) | 15 Feb 2026, 05:59 | 27 h | 109 h | -65 (red) | 11 / 13 % |
| 3026212451862811904 (was the weakest grade, C) | 1 Mar 2026, 04:58 | 1.1 h | 12 h | -0.4 (red), +1.0 (green) | 14 / 14, 13 / 13 % |
| 3134409373900610176 | 27 Sep 2026, 07:40 | 4.6 h | 106 h | -22 (green) | 11 / 15 % |
| TIC 247399113 | 2 Jul 2026, 11:34 | 0.7 h | 8 h | -0.3 (red) | 6 / 7 % |
| TIC 783243 | 15 Sep 2026, 05:15 | 0.3 h | 8 h | -2.1 (green) | 10 / 10 % |

All 160 looks, also those where nothing was seen: [blind_test.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/calculated_eclipses/blind_test.csv).

I also ran the two public programs, [make_observations.py](make_observations.py) and [score2.py](score2.py), from nothing on the first list for this year. Many looks at one eclipse count like at most four, so that a single well-watched eclipse cannot decide the test: 31 eclipses looked at, 10 hits, no miss, 10.3 dark looks for 8.3 expected (4.2 to 12.6). Verdict of the program: success.

**One rule was changed after the first look, and here is why.** The first count gave 16 dark looks for 15.7 expected (share 50.4 %). Three of the 16 had alerts with a very large error. On at least one of those pictures seven neighbouring stars seemed to lose light in the same second: a cloud. So alerts with an error above 0.12 magnitudes are now left out, in the test year and in the earlier years alike. The table shows the count after this change. Both versions pass.

**What it does not show.** 32 and 14 eclipses are not many. The windows of the slowest stars are days long, so a dark look there says less. A look without an alert is no proof that nothing happened. Whether a single star is right, only pictures through a whole eclipse can tell.

**What follows.** The same alerts work for the coming eclipses: a hit can be seen the next day, not years later. The program is [make_observations.py](make_observations.py), the test itself is in [code/calculated_eclipses/v2](../code/calculated_eclipses/v2).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed. Data: ZTF alerts through the ALeRCE broker, ZTF exposure list from IRSA, ZTF data release 24 through SNAD.*
