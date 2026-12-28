import pyarrow.parquet as p,numpy as np
C=['object_id','right_ascension','declination','mag_segmentation','segmentation_area','kron_radius','ellipticity','cutout_width_arcsec','jpg_loc_gz_arcsinh_vis_only','smooth-or-featured_featured-or-disk_fraction','disk-edge-on_no_fraction','has-spiral-arms_yes_fraction','warning_galaxy_fails_training_cuts','tile_index']
T=p.read_table('q1/morphology_catalogue.parquet',columns=C).to_pandas(); print(len(T)); print(T.iloc[0].to_dict())
T['field']=np.where(T.declination>0,'N',np.where(T.right_ascension<57,'F','S')); print(T.groupby('field')[['right_ascension','declination']].agg(['min','max']),T.field.value_counts().to_dict(),T.warning_galaxy_fails_training_cuts.value_counts().to_dict())
a,b,c=(T[C[i]] for i in(9,10,11))
for x in(.5,.7): k=(a>x)&(b>x)&(c>x); print('all three >',x,k.sum(),T[k].field.value_counts().to_dict(),'mag',T[k].mag_segmentation.quantile([.05,.25,.5,.75,.95]).round(1).tolist(),'width',T[k].cutout_width_arcsec.quantile([.05,.5,.95]).round(1).tolist())
T['s1']=(a>.5)&(b>.5)&(c>.5); T.to_pickle('T.pkl')
