import subprocess,numpy as np,sys
r=subprocess.run(f"ffmpeg -v error -i {sys.argv[1]} -vf scale=270:480,format=gray -f rawvideo -",shell=True,capture_output=True).stdout
a=np.frombuffer(r,np.uint8).reshape(-1,480,270).astype(int);d=np.abs(np.diff(a,axis=0)).mean((1,2));g=lambda i,j:round(float(np.abs(a[i]-a[j]).mean()),2)
print(len(a),'seam',g(-1,0),'around',g(-2,-1),g(0,1),'spikes',[(round((i+1)/30,2),round(float(d[i]),1)) for i in range(1,len(d)-1) if d[i]>1.2 and d[i]>2.2*max(d[i-1],d[i+1])])
