# drawing only: the voice engine is loaded without its model, so only its tokenizer works
import importlib.util, glob, sys, os
p = glob.glob("/usr/local/lib/python3*/site-packages/kokoro_onnx")[0]; __path__ = [p]
from kokoro_onnx.tokenizer import Tokenizer
class Kokoro:
    def __init__(s,*a,**k): s.tokenizer = Tokenizer()
    def create(s,*a,**k): raise RuntimeError("voice asked for in a drawing-only run")
