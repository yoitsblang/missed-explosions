"""Which of DESI's two answers does SDSS agree with?

Rule fixed in RULES.md entry 11, addition of 11:57 ET, before this ran.
No threshold, no tuning: for each disagreeing repeat, find the SDSS
quasar spectrum within 1 arcsecond that is alone inside 3, with a clean
flag, and see which DESI value is nearer in (1 + z).
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pairs as P

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    ra, de, z = P.read(os.path.join(HERE, "desi_qso.csv"))
    o = np.lexsort((de, ra))
    ras, des, zs = ra[o], de[o], z[o]
    same = (np.diff(ras) == 0) & (np.diff(des) == 0)
    i = np.flatnonzero(same)
    za, zb = zs[i], zs[i + 1]
    d = np.abs(za - zb) / (1.0 + np.minimum(za, zb))
    sel = d > 0.01
    k = i[sel]
    print("disagreeing repeats: %d" % len(k))

    S = []
    for n in range(4):
        f = os.path.join(HERE, "sdss_flag_%d.csv" % n)
        a = np.loadtxt(f, delimiter=",", skiprows=1, usecols=(0, 1, 2, 3))
        S.append(a)
    S = np.vstack(S)
    S = S[S[:, 3] == 0]
    print("clean SDSS quasar spectra: %d" % len(S))

    j = P.match(ras[k], des[k], S[:, 0], S[:, 1])
    ok = j >= 0
    print("with an SDSS spectrum inside 1 arcsec and alone inside 3: %d"
          % int(ok.sum()))

    zsd = S[j[ok], 2]
    A, B = za[sel][ok], zb[sel][ok]
    dA = np.abs(A - zsd) / (1.0 + zsd)
    dB = np.abs(B - zsd) / (1.0 + zsd)
    # A is the row that sorted first; the primary is not known from the
    # file, so report both the raw split and, separately, the case where
    # SDSS sits on neither.
    near_a = int((dA < dB).sum())
    near_b = int((dB < dA).sum())
    print("\nSDSS is nearer to the first of the two DESI values: %d" % near_a)
    print("SDSS is nearer to the second:                        %d" % near_b)
    agree_one = int(((np.minimum(dA, dB) <= 0.01)).sum())
    agree_none = int((np.minimum(dA, dB) > 0.01).sum())
    print("SDSS lands within 1%% of one of the two:              %d" % agree_one)
    print("SDSS agrees with neither:                            %d" % agree_none)

    with open(os.path.join(HERE, "self_vs_sdss.csv"), "w", newline="\n") as f:
        f.write("ra,dec,z_desi_a,z_desi_b,z_sdss,nearer\n")
        for n in range(int(ok.sum())):
            f.write("%.6f,%.6f,%.5f,%.5f,%.5f,%s\n"
                    % (ras[k][ok][n], des[k][ok][n], A[n], B[n], zsd[n],
                       "a" if dA[n] < dB[n] else "b"))
    print("wrote self_vs_sdss.csv")


main()
