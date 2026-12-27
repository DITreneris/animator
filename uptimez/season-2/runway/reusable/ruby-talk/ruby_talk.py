"""Ruby talks into the microphone: Tomas's green-screen take of 24 Dec 2026 (1280x720, 24 fps), pictures 0-31, keyed on clear ground, 1920x1080.
Later pictures are not used: at 34-42 the microphone floats between her hands.   python3 ruby_talk.py <take.mp4> -> ruby_talk.webm"""
import os, sys, subprocess, numpy as np, cv2
H_ = os.path.dirname(os.path.abspath(__file__)); W_, H = 1920, 1080
def read(p=H_ + '/ruby_talk.webm'):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-i', p, '-f', 'rawvideo', '-pix_fmt', 'bgra', '-'], capture_output=True).stdout; return np.frombuffer(b, np.uint8).reshape(-1, H, W_, 4)
if __name__ == '__main__':
    sys.path.insert(0, H_ + '/../ruby-mic'); import ruby_key as K
    v = cv2.VideoCapture(sys.argv[1]); p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '1920x1080', '-r', '24', '-i', '-', '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-crf', '12', '-b:v', '0', H_ + '/ruby_talk.webm'], stdin=subprocess.PIPE); K.tidy = lambda f: f
    for i in range(32): p.stdin.write(K.key(v.read()[1]).tobytes())
    p.stdin.close(); p.wait(); print(read().shape)
