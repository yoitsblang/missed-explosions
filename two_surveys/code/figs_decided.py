"""The ten objects the picture decides."""
import csv, io, os
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(io.open(os.path.join(HERE, 'rejected_high_z.csv'), encoding='utf-8')))
plt.rcParams.update({'figure.facecolor': '#0d0d10', 'text.color': '#e8e8ea', 'font.size': 10})
ORANGE, BLUE = '#f08a3c', '#4e8ff7'
fig, axes = plt.subplots(2, 5, figsize=(15, 8.2))
for k, (r, ax) in enumerate(zip(rows, axes.ravel())):
    img = mpimg.imread(os.path.join(HERE, 'cut/obj%02d.jpg' % k))
    ax.imshow(img)
    ax.set_xticks([]); ax.set_yticks([])
    col = ORANGE if r['which_survey_is_wrong'] == 'SDSS' else BLUE
    for sp in ax.spines.values():
        sp.set_color(col); sp.set_linewidth(2)
    ax.set_title('%s says %.2f, the other says %.2f'
                 % (r['which_survey_is_wrong'], float(r['rejected_value']),
                    float(r['kept_value'])), fontsize=10, color=col, pad=7)
    ax.set_xlabel('r = %.1f   %s' % (float(r['modelmag_r']),
                  r['likely_swapped_lines'].replace('Halpha', 'H-alpha').replace('Lya', 'Ly-alpha')),
                  fontsize=9, color='#b8b8bc', labelpad=6)
fig.suptitle('Ten quasars the picture decides: each is a resolved galaxy, so the far value cannot be right',
             fontsize=13, y=0.975)
fig.text(0.5, 0.012,
         'Each box is 31 arcseconds. Pictures: DESI Legacy Imaging Surveys, NOIRLab/NSF/AURA.   '
         'Orange = the SDSS value is rejected,  blue = the DESI value is rejected.',
         ha='center', fontsize=9, color='#b8b8bc')
fig.subplots_adjust(hspace=0.30, wspace=0.06, top=0.90, bottom=0.08, left=0.02, right=0.98)
fig.savefig(os.path.join(HERE, 'fig/decided.png'), dpi=140)
print('wrote fig/decided.png')
