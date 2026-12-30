# Cena 3D do barracão de insumos – Fazenda Santa Adriana II
import bpy, math, random, sys
from mathutils import Vector
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
L=35.0; D=15.0; H=4.6; BW=7.0   # comprimento, fundo, pé-direito, largura do box
X0=-L/2

def mat(name,col,rough=0.8,metal=0.0,noise=0.0,scale=4.0,bump=0.0,wave=0.0):
    m=bpy.data.materials.new(name); m.use_nodes=True
    nt=m.node_tree; b=nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*col,1); b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal
    if noise>0:
        n=nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=scale; n.inputs["Detail"].default_value=6
        r=nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color=(*[c*(1-noise) for c in col],1); r.color_ramp.elements[1].color=(*[min(1,c*(1+noise)) for c in col],1)
        nt.links.new(n.outputs["Fac"],r.inputs["Fac"]); nt.links.new(r.outputs["Color"],b.inputs["Base Color"])
    if wave>0:
        w=nt.nodes.new("ShaderNodeTexWave"); w.inputs["Scale"].default_value=wave; w.bands_direction='X'
        bp=nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=0.6
        nt.links.new(w.outputs["Fac"],bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"],b.inputs["Normal"])
    return m

M=dict(
 terra=mat("terra",(0.34,0.12,0.05),0.95,noise=0.35,scale=0.5),
 grama=mat("grama",(0.16,0.30,0.07),0.95,noise=0.3,scale=0.8),
 concreto=mat("concreto",(0.62,0.61,0.58),0.9,noise=0.08,scale=8),
 parede=mat("parede",(0.93,0.91,0.88),0.85),
 tijolo=mat("tijolo",(0.55,0.22,0.13),0.9,noise=0.15,scale=20),
 telha=mat("telha",(0.075,0.08,0.085),0.75,wave=6),
 madeira=mat("madeira",(0.36,0.27,0.18),0.85,noise=0.15,scale=10),
 bag=mat("bag",(0.92,0.92,0.90),0.9,noise=0.06,scale=6),
 alca=mat("alca",(0.15,0.35,0.70),0.8),
 saco=mat("saco",(0.95,0.94,0.90),0.9),
 sacoverde=mat("sacoverde",(0.15,0.45,0.20),0.8),
 sacoazul=mat("sacoazul",(0.12,0.28,0.62),0.8),
 sacoamarelo=mat("sacoamarelo",(0.85,0.62,0.10),0.8),
 palete=mat("palete",(0.55,0.42,0.25),0.9),
 vermelho=mat("vermelho",(0.62,0.06,0.04),0.45),
 preto=mat("preto",(0.03,0.03,0.03),0.8),
 cinza=mat("cinza",(0.35,0.35,0.36),0.5,metal=0.6),
 bau=mat("bau",(0.88,0.88,0.86),0.5,metal=0.2),
 tronco=mat("tronco",(0.45,0.40,0.34),0.9),
 folha=mat("folha",(0.10,0.22,0.06),0.9,noise=0.3,scale=3),
 pele=mat("pele",(0.55,0.38,0.27),0.7),
 camisa=mat("camisa",(0.15,0.30,0.55),0.8),
 calca=mat("calca",(0.18,0.18,0.22),0.8),
 capacete=mat("capacete",(0.95,0.95,0.95),0.4),
 porta=mat("porta",(0.30,0.32,0.34),0.5,metal=0.5),
)

def box(name,loc,size,m,rot=(0,0,0),bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; o.scale=size
    bpy.ops.object.transform_apply(scale=True)
    if bevel>0:
        bv=o.modifiers.new("b","BEVEL"); bv.width=bevel; bv.segments=2
    o.data.materials.append(m); return o
def cyl(name,loc,r,d,m,rot=(0,0,0),v=24):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=d,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; o.data.materials.append(m)
    bpy.ops.object.shade_smooth(); return o
def sph(name,loc,r,m,sc=(1,1,1)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=r,location=loc)
    o=bpy.context.object; o.name=name; o.scale=sc; o.data.materials.append(m); return o

# chão
bpy.ops.mesh.primitive_plane_add(size=2400,location=(0,0,-0.01)); g=bpy.context.object; g.data.materials.append(M["grama"])
bpy.ops.mesh.primitive_circle_add(vertices=48,radius=1,fill_type='NGON',location=(0,-6,0)); t=bpy.context.object
t.scale=(48,30,1); t.data.materials.append(M["terra"])
# laje
box("laje",(0,0,0.06),(L+0.6,D+0.6,0.12),M["concreto"])

# box 1 = oficina (fechado) na esquerda; boxes 2..5 = insumos
ROOT=bpy.data.collections.new("barracao"); sc.collection.children.link(ROOT)
# pilares frente e fundo (madeira)
for i in range(6):
    x=X0+i*BW
    for y in (-D/2,D/2):
        box("pilar",(x,y,H/2),(0.25,0.25,H),M["madeira"])
# paredes divisórias de concreto entre boxes (2,2 m) e parede do fundo
for i in range(1,5):
    x=X0+i*BW
    box("divisoria",(x,0.6,1.1),(0.2,D-1.2,2.2),M["concreto"])
box("fundo",(BW/2,D/2,1.25),(L-BW,0.2,2.5),M["concreto"])
box("fundo_tabua",(BW/2,D/2,3.4),(L-BW,0.08,1.8),M["madeira"])
# oficina fechada: paredes brancas com barrado de tijolo
ox=X0+BW/2
for (loc,size) in [((X0,0,H/2),(0.2,D,H)),((ox,D/2,H/2),(BW,0.2,H)),((X0+BW,0,H/2),(0.2,D,H))]:
    box("of_parede",loc,size,M["parede"])
fr=box("of_frente",(ox,-D/2,H/2+0.45),(BW,0.2,H-0.9),M["parede"])
box("of_barrado",(ox,-D/2-0.01,0.45),(BW,0.22,0.9),M["tijolo"])
box("of_barrado2",(X0-0.01,0,0.45),(0.22,D,0.9),M["tijolo"])
box("of_porta",(ox+1.2,-D/2-0.12,1.3),(2.4,0.06,2.6),M["porta"])
# telhado (2 águas baixas, telha escura)
roof=bpy.data.objects.new("telhado",None); sc.collection.objects.link(roof)
inc=math.radians(9); half=D/2+1.0; w=half/math.cos(inc)
for s in (-1,1):
    o=box("telha",(0,s*half/2,H+0.35+math.tan(inc)*half/2),(L+1.6,w,0.06),M["telha"],rot=(-s*inc,0,0))
    o.parent=roof
cum=box("cumeeira",(0,0,H+0.35+math.tan(inc)*half),(L+1.6,0.5,0.12),M["telha"]); cum.parent=roof
for i in range(6):
    x=X0+i*BW
    tr=box("tesoura",(x,0,H+0.15),(0.15,D+0.4,0.25),M["madeira"]); tr.parent=roof

# ---- conteúdo dos boxes ----
def bigbag(x,y,z,m=M["bag"],s=1.0):
    box("bigbag",(x,y,z+0.6*s),(1.05*s,1.05*s,1.2*s),m,bevel=0.08)
    for dx in (-0.4,0.4):
        box("alca",(x+dx*s,y,z+1.25*s),(0.06,0.5*s,0.12),M["alca"])
def palete_sacos(x,y,m_fx,cam=6):
    box("palete",(x,y,0.19),(1.2,1.0,0.14),M["palete"])
    for k in range(cam):
        for (dx,dy) in [(-0.3,-0.25),(0.3,-0.25),(-0.3,0.25),(0.3,0.25)] if k%2==0 else [(-0.25,-0.3),(0.25,-0.3),(-0.25,0.3),(0.25,0.3)]:
            b=box("saco",(x+dx,y+dy,0.32+k*0.16),(0.58 if k%2==0 else 0.48,0.48 if k%2==0 else 0.58,0.15),M["saco"],bevel=0.04)
        box("faixa",(x,y-0.505,0.32+k*0.16),(1.0,0.01,0.06),m_fx)

def bx(i): return X0+(i-1)*BW+BW/2   # centro do box i (1..5)
# BOX 2 (i=2): milho em big bag 700 kg (bags amarelados)
mm=mat("milho_bag",(0.93,0.88,0.70),0.9)
for c in range(5):
    for r in range(7):
        n=2 if (c+r)%3 else 1
        for z in range(n): bigbag(bx(2)-2.4+c*1.2,-3.6+r*1.45+1.0,0.12+z*1.25,mm)
# BOX 3: farelo de soja big bag 400 kg (menores)
for c in range(5):
    for r in range(5):
        for z in range(2 if r>1 else 1): bigbag(bx(3)-2.4+c*1.2,-1.5+r*1.3+1.0,0.12+z*1.05,M["bag"],0.85)
# BOX 4: núcleo, sal branco e ureia em sacos (paletes)
for c in range(4):
    for r in range(6):
        palete_sacos(bx(4)-2.1+c*1.4,-3.0+r*1.6+0.8,[M["sacoazul"],M["sacoamarelo"],M["saco"]][c%3],cam=5+(r%3))
# BOX 5: sal mineral (Fertitec) em sacos
for c in range(4):
    for r in range(6):
        palete_sacos(bx(5)-2.1+c*1.4,-3.0+r*1.6+0.8,M["sacoverde"],cam=6+(c%2))
# oficina: bancada e prateleiras
box("bancada",(ox-1.5,D/2-1.0,0.9),(3.5,0.8,0.08),M["madeira"])
for k in range(4): box("prateleira",(X0+0.5,-2+k*1.6,1.2),(0.5,1.4,2.4),M["cinza"])

# ---- trator vermelho ----
def trator(x,y,rz):
    t=bpy.data.objects.new("trator",None); sc.collection.objects.link(t)
    parts=[box("t_corpo",(0,0.6,1.25),(1.0,2.2,0.9),M["vermelho"],bevel=0.1),
           box("t_capo",(0,1.7,1.15),(0.9,1.4,0.7),M["vermelho"],bevel=0.1),
           box("t_cabine",(0,-0.4,2.9),(1.7,1.6,0.08),M["vermelho"]),
           box("t_banco",(0,-0.4,1.85),(0.5,0.5,0.5),M["preto"]),
           cyl("t_escape",(0.35,2.0,2.1),0.06,1.2,M["preto"])]
    for sx in (-0.65,0.65):
        for sy in (-0.95,0.15): parts.append(box("t_poste",(sx,sy-0.4+0.4,2.35),(0.06,0.06,1.1),M["preto"]))
    for sx in (-1,1):
        parts.append(cyl("t_roda_t",(sx*0.95,-0.4,0.85),0.85,0.55,M["preto"],rot=(0,math.pi/2,0)))
        parts.append(cyl("t_aro_t",(sx*1.0,-0.4,0.85),0.45,0.5,M["vermelho"],rot=(0,math.pi/2,0)))
        parts.append(cyl("t_roda_d",(sx*0.8,2.0,0.55),0.55,0.4,M["preto"],rot=(0,math.pi/2,0)))
        parts.append(cyl("t_aro_d",(sx*0.84,2.0,0.55),0.28,0.36,M["vermelho"],rot=(0,math.pi/2,0)))
    for p in parts: p.parent=t
    t.location=(x,y,0.1); t.rotation_euler=(0,0,rz); return t
trator(bx(5)+9.0,-D/2-4,math.radians(-60))
# ---- caminhão baú (lateral esquerda, como na foto) ----
cam=bpy.data.objects.new("caminhao",None); sc.collection.objects.link(cam)
ps=[box("c_bau",(0,0,2.3),(2.5,8.0,2.8),M["bau"],bevel=0.05),box("c_chassi",(0,0.5,0.8),(2.2,10.0,0.3),M["preto"]),
    box("c_cabine",(0,5.2,1.9),(2.4,2.0,2.4),M["vermelho"],bevel=0.15),box("c_vidro",(0,6.21,2.4),(2.0,0.02,0.9),M["preto"])]
for sy in (-3,-1.8,4.8):
    for sx in (-1,1): ps.append(cyl("c_roda",(sx*1.05,sy,0.5),0.5,0.35,M["preto"],rot=(0,math.pi/2,0)))
for p in ps: p.parent=cam
cam.location=(X0-4.5,-2,0.0)
# ---- pessoas ----
def pessoa(x,y,rz=0):
    pp=bpy.data.objects.new("pessoa",None); sc.collection.objects.link(pp)
    a=[box("p_perna",(0,0,0.45),(0.32,0.2,0.9),M["calca"]),box("p_tronco",(0,0,1.2),(0.42,0.24,0.62),M["camisa"],bevel=0.05),
       sph("p_cab",(0,0,1.65),0.13,M["pele"]),sph("p_cap",(0,0,1.73),0.15,M["capacete"],sc=(1,1,0.6))]
    for p in a: p.parent=pp
    pp.location=(x,y,0.12); pp.rotation_euler=(0,0,rz); return pp
for (x,y,r) in [(bx(2)+3.0,-D/2+1.5,0.3),(bx(3)-2.5,-D/2+2.2,-0.5),(bx(4)+0.5,-D/2+1.2,2.6),(bx(5)-1.0,-D/2-2.5,1.0),(ox+2.4,-D/2-1.5,0.2)]:
    pessoa(x,y,r)
# ---- eucaliptos atrás ----
for k in range(26):
    x=random.uniform(-45,45); y=random.uniform(13,30)
    if abs(x)<22 and y<16: continue
    h=random.uniform(14,22)
    cyl("tronco",(x,y,h/2),0.22,h,M["tronco"],v=10)
    for j in range(5):
        sph("copa",(x+random.uniform(-1.6,1.6),y+random.uniform(-1.6,1.6),h*random.uniform(0.62,0.98)),random.uniform(1.5,2.6),M["folha"],sc=(1,1,0.8))
for k in range(30):   # árvores baixas espalhadas no pasto
    a=random.uniform(0,2*math.pi); r=random.uniform(55,110); x=r*math.cos(a); y=r*math.sin(a)
    h=random.uniform(4,7); cyl("tronco",(x,y,h/2),0.18,h,M["tronco"],v=8); sph("copa",(x,y,h),random.uniform(2.2,3.5),M["folha"],sc=(1,1,0.7))

# ---- luz e céu ----
w=bpy.data.worlds.new("ceu"); sc.world=w; w.use_nodes=True
nt=w.node_tree; bg=nt.nodes["Background"]; sky=nt.nodes.new("ShaderNodeTexSky")
try: sky.sky_type='MULTIPLE_SCATTERING'
except Exception:
    try: sky.sky_type='NISHITA'
    except Exception: pass
sky.sun_elevation=math.radians(48); sky.sun_rotation=math.radians(210)
nt.links.new(sky.outputs["Color"],bg.inputs["Color"]); bg.inputs["Strength"].default_value=0.25
bpy.ops.object.light_add(type='SUN',location=(0,0,30)); sun=bpy.context.object
sun.data.energy=4.2; sun.data.angle=math.radians(2); sun.rotation_euler=(math.radians(42),math.radians(-18),math.radians(30))
sc.view_settings.view_transform='AgX'; sc.view_settings.exposure=-2.2
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[sys.argv.index("--")+1])
print("ok")
