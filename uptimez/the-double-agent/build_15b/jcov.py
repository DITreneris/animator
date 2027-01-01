import cover_da15b_parts as CV, cover_da15_parts, importlib, da_hd15
exec(open("/tmp/b15/j1.py").read()[open("/tmp/b15/j1.py").read().index("def guard"):].split("\n\n")[0].split("\ndef ")[0]) if "guard" not in globals() else None
importlib.reload(da_hd15); importlib.reload(cover_da15_parts); importlib.reload(CV)
try:
    guard("7.4",lambda: CV.cover("2",D)).save("/tmp/b15/cov_2n.png"); guard("7.4",lambda: CV.cover("2",D,title=False)).save("/tmp/b15/bare_2n.png")
except Exception: traceback.print_exc(file=sys.stdout)

cover_da15_parts.checks([("/tmp/b15/cov_2.png","/tmp/b15/bare_2.png"),("/tmp/b15/cov_2n.png","/tmp/b15/bare_2n.png")],"/tmp/b15/cover_checks2.png")
