# Blind test of both eclipse lists with the ZTF alerts of missing light. Written 27 Dec 2026, 08:12 ET, before any alert was compared with a predicted date
(I had seen a printed list of the first five alerts of 79 stars, without dates of eclipses next to them.)
- The dates come from ZTF pictures up to 21 Oct 2025 (MJD 60969.5, SNAD DR24) and TESS. ZTF alerts after that were never used. They are the test.
- Predictions: the same programs that made the forecasts (pub.py; second_witness.csv), for MJD 60975 to 61402. No change of any period, length, depth or error.
- Looks: every public ZTF picture (IRSA list, green and red, up to MJD 61340) of the fields of a star. DARK if a negative alert within 2.5 arcsec exists at the time of the picture and
  the missing light is at least half of the listed depth (normal light = median of the star in ZTF in that filter); otherwise not dark.
- An alert can be missing although the star is dark. That share is measured on the past (known dark ZTF points before MJD 60969.5), before the test period is opened.
- Success: (a) dark looks near the dates = expected number times that share, inside the 95 % range of the invented skies of score2.py; (b) squared error smaller than that of the opponent;
  (c) outside the windows dark looks are at least 10 times rarer per look than inside.
- Both lists separately and together. Result goes on the pages, whatever it is.

Share fixed before the test (27 Dec 2026, 08:14 ET): 351 of 611 dark ZTF points of the past taken on public pictures have an alert (57.4 %), 87.8 % of the public pictures give a ZTF point: share = 50.4 %. (First count without the filter 'public picture': 37 %, dropped because private pictures never give a public alert.)

After the test (08:18 ET): three of the 16 dark looks had alerts with an error of about 0.2 magnitudes, from cloudy pictures. Alerts with an error over 0.12 are now left out in the past and in the test alike: share 43.7 % (304 of 611, times 87.8 %), result 13 dark looks for 13.6 expected, second list 2 for 2.2.
