import poster as P,json; from scipy.integrate import quad
lb=lambda z:977.8/70*quad(lambda u:1/((1+u)*(.3*(1+u)**3+.7)**.5),0,z)[0]
D={o['_n']:o for o in json.load(open('final.json'))}
it=[]
for n in (131,455,271,334,290,368,82,445,463,417,350,396):
    o=D[n]; ty=o['desi_type'].lower(); it.append((n,o['z'],f"DESI: {ty}, {lb(max(o['desi_z'],0)):.1f}   really: quasar, {lb(o['z']):.1f} billion years"))
P.make('sh/poster.png','Twelve black holes filed as galaxies','Left: the sky. Right: their light, spread into its colours from violet to infrared. Iron, magnesium and carbon gas cut the deep gaps, and the software took the leftovers for galaxies.',it,foot='Spectra: DESI Data Release 1 (CC BY 4.0). Pictures: DESI Legacy Imaging Surveys. Read by Brandon Lang with Claude, an AI by Anthropic, 29 December 2026. Not peer reviewed.')
