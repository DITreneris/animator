import sys; sys.path.insert(0,'.')
import da_split as D
D.LOW81[0]=True; D._end15b=lambda: None; D._end_dir=lambda: '/tmp/da_15b_end_canon_desk_gem_low_seat'
last=None
for j in range(81):
    if j%2==0: last=D.s81_hold((j+9)/30.0)
    last.write_to_png('/tmp/b15/n_81h/%04d.png'%j)
