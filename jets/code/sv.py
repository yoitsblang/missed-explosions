import sys,csv,io,json,math; sys.path.insert(0,'DATA/misfit'); from sq import q
t=q("SELECT * FROM fermi_blazar",100); open('sdssv/fermi_blazar.csv','w',encoding='utf8').write(t); L=t.splitlines(); print(len(L)); print('\n'.join(L[:5])[:1500])
