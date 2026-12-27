# all light curves so far of the real sample (not the control stars) -> pick_now.json
import glob,os,json
A=set(json.load(open('pick_all.json')))|set(json.load(open('pick_300.json')));C=set(json.load(open('pickc.json')));L=[int(os.path.basename(f)[:-5]) for f in glob.glob('lc/*.json')];L=[i for i in L if i in A and i not in C];json.dump(L,open('pick_now.json','w'));print(len(L),'real stars')
