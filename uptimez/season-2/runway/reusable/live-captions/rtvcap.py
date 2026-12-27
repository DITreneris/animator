"""The caption of the approved Ruby TV films, run from their own source (02-suzan/film: ruby_tv_1_2_boards_v4.cap with next_boards' ink and text); nothing is copied by hand."""
import ast,os,cairo,numpy as np
D=os.path.dirname(os.path.abspath(__file__))+"/../../../ruby-tv/02-suzan/film/"
class B: FAULTS=[]
ns=dict(cairo=cairo,np=np,B=B)
def take(f,names):
    s=open(D+f).read()
    for n in ast.parse(s).body:
        t=[n.name] if isinstance(n,ast.FunctionDef) else [getattr(e,"id",None) for g in getattr(n,"targets",[]) for e in (g.elts if isinstance(g,ast.Tuple) else [g])]
        if set(t)&set(names): exec(compile(ast.Module([n],[]),f,"exec"),ns)
take("ruby_tv_next_boards_v1.py",("INK","CREAM","RED","GOLD","ink","text")); take("ruby_tv_1_2_boards_v4.py",("Z","cap"))
cap=ns["cap"]
