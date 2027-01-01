"""The turning planet. Without arguments this prints the 28 cameras for planet.py.
python art/brand/turn.py FRAMES OUT.webp joins the finished pictures, there and back."""
import sys,glob,math
N=28
if len(sys.argv)<3:
    swing=[math.pi*(i/(N-1)-.5) for i in range(N)]
    print(*(f't{i:02d}:{46*math.sin(a):.3f}:{-16-5*math.cos(a):.3f}:75:100:0:0:0' for i,a in enumerate(swing)))
else:
    from PIL import Image
    f=[Image.open(p).convert('RGBA') for p in sorted(glob.glob(sys.argv[1]+'/t*.png'))]; q=f+f[-2:0:-1]
    q[0].save(sys.argv[2],save_all=True,append_images=q[1:],duration=[90]*len(q),loop=0,quality=78,method=4)
