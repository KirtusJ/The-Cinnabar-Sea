import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gong import *
def emblem(name):
    """96 x 96 with straight alpha, from a 576 square"""
    wl(None); s=bpy.context.scene; n=576; s.camera.data.ortho_scale=8.2; s.render.engine='BLENDER_EEVEE'; s.eevee.taa_render_samples=8; s.view_settings.view_transform='Standard'; s.render.film_transparent=True
    s.render.resolution_x=s.render.resolution_y=n; s.render.resolution_percentage=100; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; raw=os.path.join(HERE,'_raw_'+name+'.png'); s.render.filepath=raw; bpy.ops.render.render(write_still=True)
    im=bpy.data.images.load(raw); a=np.zeros(n*n*4,np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); os.remove(raw); a=a.reshape(n,n,4)[::-1].astype(float); a[:,:,:3]*=a[:,:,3:]
    a=a.reshape(96,6,96,6,4).mean((1,3)); al=a[:,:,3:]; c=np.where(al>0,a[:,:,:3]/np.maximum(al,1e-6),0); p=np.pad(c*al,((1,1),(1,1),(0,0))); bl=(p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:])/4; c=np.where(al>.98,np.clip(c+.35*(c-bl),0,1),c); q=np.dstack([np.clip(c*1.04,0,1),al[:,:,0]]); png(name,q)
    z=(q*255+.5).astype(np.uint8)[:,:,[2,1,0,3]]; open(os.path.join(HERE,'..','..','catalog',name+'.bgra'),'wb').write(z.tobytes()); s.render.filepath='//'+name+'.png'; print('RENDERED',name)
el=lambda rx,rz,z=0,n=80:[(rx*math.cos(t),z+rz*math.sin(t)) for t in np.linspace(0,2*math.pi,n,endpoint=False)]
def go():
    begin('fallmap0',light=(-.5,-.5,.75),rim=(.6,-.1,.7)); Z=-.55
    poly(el(3.75,2.5,Z-.28),12,'#1b4f54',.16); poly(el(3.75,2.5,Z),11,'#a9dcc8',.0); poly(el(3.5,2.28,Z),10.9,'#1d5257',.0); poly(el(3.3,2.05,Z-.12),10.8,'#0b262d',.0); poly(el(2.3,1.3,Z-.35),10.7,'#123a41',0)
    line([(3.62*math.cos(t),Z+2.4*math.sin(t)) for t in np.linspace(math.pi*.05,math.pi*.95,40)],10.5,.1,'#f4f8ea',True)
    for x,z,w in((-2.1,.35,.75),(2.15,.3,.75),(1.75,-1.55,.95)): roof(x,z,w,w*.85,8-z*-.1,wall=False,ow=.09)
    poly([(-1.5,-.75),(1.5,-.75),(1.2,-.2),(-1.2,-.2)],6.5,'#c8452c',.08); roof(0,.35,1.35,1.05,6,ow=.09,th=.4); roof(0,1.5,.85,.75,5.9,ow=.09,th=.2)
    coil([(-3.1,4.6,-2.2),(-2.9,4,-.9),(-1.9,3.6,-.35),(-.9,3.4,-1.0),(-.75,3.6,-2.3)],.42,end=2,ow=.08,ups=[(-1,-.3,0),(-.8,-.3,.6),(0,-.3,1),(.8,-.3,.6),(1,-.3,0)],scale_every=.6)
    for x in(-3.05,-.8): line(el(.62,.17,-1.95,30)[15:]+[(x*0+.62,-1.95)],3,.07,'#cfeadb') if False else line([(x+.66*math.cos(t),-2.0+.2*math.sin(t)) for t in np.linspace(math.pi,2*math.pi,20)],3,.09,'#cfeadb')
    lid=[(3.75*math.cos(t),Z+2.5*math.sin(t)) for t in np.linspace(math.pi*1.02,math.pi*1.98,50)]; poly(lid+[(a*.95,b+.12) for a,b in lid[::-1]],2.5,'#a9dcc8',.05); poly(lid+[(a,b-.30) for a,b in lid[::-1]],2.4,'#1b4f54',.10)
    emblem('fallmap0')
    begin('fallmap1',light=(-.8,-.4,.5),rim=(-.6,-.1,.8)); R=random.Random(4)
    poly(el(3.75,2.5,Z-.2),12,'#9fb0b4',.16); poly(el(3.75,2.5,Z),11,'#f3f0e4',.05)
    for i in range(9): t=i*.7+.2; line([(.9*math.cos(t),Z-.3+.5*math.sin(t)),(2.1*math.cos(t+.12),Z+1.35*math.sin(t+.12)),(3.6*math.cos(t),Z+2.4*math.sin(t))],10.8,.07,'#a9b6b4')
    line(el(2.1,1.3,Z)+[(2.1,Z)],10.8,.06,'#a9b6b4')
    poly([(.9,-1.0),(3.1,-.45),(3.2,-.8),(1.2,-1.6),(-.9,-1.6)],10,'#9db0b6',0)
    N=7
    for i in range(N):
        z0=-1.55+.56*i; w0=1.25-.09*i; poly([(w0-.3,z0),(w0+.35,z0+.12),(w0+.26,z0+.68),(w0-.39,z0+.56)],9-.01*i,'#571217',.07); poly([(-w0-.3,z0),(w0-.3,z0),(w0-.3,z0+.28),(-w0-.3,z0+.28)],8.9-.01*i,'#8f201d',.07); poly([(-w0-.3,z0+.28),(w0-.3,z0+.28),(w0-.39,z0+.56),(-w0-.21,z0+.56)],8.8-.01*i,'#f7f4ea' if i in(0,1,3) else '#dd4b30',.07)
    for x,z,w,h in((-.6,-1.85,1.5,.5),(1.3,-1.75,.9,.42),(-2.6,-.5,.6,.4),(2.75,.1,.5,.35)): q=sp([(x-w,z),(x-.5*w,z+.55*h),(x-.1*w,z+h),(x+.35*w,z+.6*h),(x+w,z),(x,z-.2*h)],30); poly(q,4+z,'#fffdf4',.08,'#5f7078')
    emblem('fallmap1')
if __name__=='__main__': go()
