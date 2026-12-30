# Câmera, telhado, âncoras das etiquetas e render dos quadros
import bpy, sys, math, json, os
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
args=sys.argv[sys.argv.index("--")+1:]
blend,outdir=args[0],args[1]; only_json=len(args)>2 and args[2]=="json"
bpy.ops.wm.open_mainfile(filepath=blend)
sc=bpy.context.scene
FPS=24; N=864
sc.render.resolution_x=540; sc.render.resolution_y=960; sc.render.resolution_percentage=100
sc.render.fps=FPS; sc.frame_start=0; sc.frame_end=N-1
cd=bpy.data.cameras.new("c"); cam=bpy.data.objects.new("cam",cd); sc.collection.objects.link(cam); sc.camera=cam; cd.lens=24
# pontos-chave: (quadro, posição, alvo, vetor "para cima")
Z=(0,0,1); X=(1,0,0)
K=[(0,(25,-33,13),(2,0,1.5),Z),
   (150,(-6,-46,13),(0,0,1.5),Z),
   (270,(-42,-14,15),(-6,0,1),Z),
   (345,(-22,-10,38),(0,0,0),Z),
   (420,(0,0.01,44),(0,0,0),X),
   (520,(0,0.01,44),(0,0,0),X),
   (590,(-10,-17,7),(-10,2,1),Z),
   (720,(14,-17,7),(14,2,1),Z),
   (790,(24,-30,14),(4,0,1),Z),
   (863,(34,-46,22),(0,0,1),Z)]
def cr(p0,p1,p2,p3,t):
    return 0.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3)
def ease(t): return t*t*(3-2*t)
def interp(f,idx):
    for i in range(len(K)-1):
        if K[i][0]<=f<=K[i+1][0]: break
    f0,f1=K[i][0],K[i+1][0]; t=ease((f-f0)/(f1-f0))
    P=[Vector(K[max(0,min(len(K)-1,j))][idx]) for j in (i-1,i,i+1,i+2)]
    if idx==3: return (P[1].lerp(P[2],t)).normalized()
    return cr(*P,t)
roof=bpy.data.objects["telhado"]
def roof_z(f):
    if f<330: return 0.0
    if f<400: return 60*ease((f-330)/70)
    if f<770: return 60.0
    if f<840: return 60*(1-ease((f-770)/70))
    return 0.0
anch={}
L=35.0; X0=-L/2; BW=7.0; D=15.0
def bx(i): return X0+(i-1)*BW+BW/2
pts={"oficina":(bx(1),0,4.8),"box1":(bx(2),0,2.6),"box2":(bx(3),0,2.2),"box3":(bx(4),0,1.6),"box4":(bx(5),0,1.6),
     "m7a":(bx(2)-3.5,D/2+1.2,0.2),"m7b":(bx(2)+3.5,D/2+1.2,0.2),"m15a":(X0+L+2.2,-D/2,0.2),"m15b":(X0+L+2.2,D/2,0.2),
     "f1":(bx(2),-D/2+1.5,2.4),"f2":(bx(3),-D/2+2.5,2.0),"f3":(bx(4),-D/2+2.0,1.6),"f4":(bx(5),-D/2+2.0,1.6)}
res=[]
for f in range(N):
    loc=interp(f,1); tgt=interp(f,2); up=interp(f,3)
    fw=(tgt-loc).normalized(); r=fw.cross(up).normalized(); u=r.cross(fw)
    from mathutils import Matrix
    m=Matrix(((r.x,u.x,-fw.x),(r.y,u.y,-fw.y),(r.z,u.z,-fw.z)))
    cam.location=loc; cam.rotation_euler=m.to_euler()
    cam.keyframe_insert("location",frame=f); cam.keyframe_insert("rotation_euler",frame=f)
    roof.location.z=roof_z(f); roof.keyframe_insert("location",frame=f)
    sc.frame_set(f) if False else None
    bpy.context.view_layer.update()
    row={}
    for k,p in pts.items():
        v=world_to_camera_view(sc,cam,Vector(p)); row[k]=[round(v.x,4),round(1-v.y,4),round(v.z,2)]
    res.append(row)
for fc in (cam.animation_data.action.fcurves if hasattr(cam.animation_data.action,"fcurves") else []):
    for kp in fc.keyframe_points: kp.interpolation='LINEAR'
os.makedirs(outdir,exist_ok=True)
json.dump(res,open(os.path.join(outdir,"ancoras.json"),"w"))
if only_json: print("json ok"); sys.exit()
sc.render.resolution_x=540; sc.render.resolution_y=960
sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=8; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'
cy.max_bounces=3; cy.diffuse_bounces=2; cy.glossy_bounces=1; cy.use_adaptive_sampling=True
sc.render.use_persistent_data=True
sc.render.filepath=os.path.join(outdir,"q_"); sc.render.image_settings.file_format='PNG'
if len(args)>2 and args[2].startswith("p:"):
    sc.render.resolution_percentage=50
    for f in [int(x) for x in args[2][2:].split(",")]:
        sc.frame_set(f); sc.render.filepath=os.path.join(outdir,"prev_%03d.png"%f); bpy.ops.render.render(write_still=True)
    sys.exit()
start=int(args[2]) if len(args)>2 else 0
sc.frame_start=start
bpy.ops.render.render(animation=True)
