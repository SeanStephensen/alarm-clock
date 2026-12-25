from vak import *
c=concept(); export_stl(c,'vak_concept.stl'); export_step(c,'vak_concept.step')
print('concept ok', round(c.volume/1000,1))
d=dummy(); export_stl(d,'vak_dummy.stl'); export_step(d,'vak_dummy.step')
print('dummy ok', round(d.volume/1000,1), d.center(CenterOf.MASS))
