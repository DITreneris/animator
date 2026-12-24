"""Where things are. Every script here takes: <season-2 dir> <uptimez repo> <work dir>; build.sh passes them."""
import os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); GEM = os.path.join(HERE, "gemini") + "/"; VOX = os.path.join(HERE, "voices") + "/"
S2_ = os.path.abspath(os.path.join(HERE, "..", "..", "..")); WALK_ = os.path.join(S2_, "runway", "reusable", "suzan-walk") + "/"; WOM_ = os.path.join(S2_, "episodes", "inserts", "word-of-mouth")
WORK = (os.path.abspath(sys.argv[3]) if len(sys.argv) > 3 else os.path.join(tempfile.gettempdir(), "ruby_tv_2")) + "/"; os.makedirs(WORK + "picks", exist_ok=True)
MODELS = os.environ.get("KOKORO_DIR", "/home/claude/models").rstrip("/") + "/"
