"""Pixart 03 + 04. Blender 5.3, run in a fresh background process."""
import bpy, math, sys, random
from math import *
from mathutils import Vector
from pathlib import Path
out=Path(__file__).resolve().parent
if not bpy.app.background: raise RuntimeError('Run in Blender background mode only')
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
random.seed(8)
def group(n,parent=None,loc=(0,0,0)):
 o=bpy.data.objects.new(n,None);S.collection.objects.link(o);o.parent=parent;o.location=loc
 return o
root=group('Pixart')
body=group('Tailoring',root)
head=group('Head',root,(0,0,3.65))
hair=group('Hair',head)
hat=group('Beanie',head)
beard=group('Beard',head)
def mat(n,c,r=.7,metal=0):
 m=bpy.data.materials.new(n);m.use_nodes=True
 rgb=[(int(c[i:i+2],16)/255)**2.2 for i in (0,2,4)]+[1]
 b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=rgb;b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=metal
 m.diffuse_color=rgb;m.roughness=r;m.metallic=metal
 return m
skin=mat('Clay','c38360');warm=mat('Ear','a65b48');lip=mat('Lip','a45344');dark=mat('Crease','50251f')
brown=mat('Espresso','2b1d1b');highlight=mat('Umber','432c22');black=mat('Ink','170f11')
white=mat('Ivory','f2dfca');iris=mat('Iris','68402b',.36);glint=mat('Light','ffffff',.24)
suit=mat('Wool','292932');pants=mat('Trouser','25252e');lapel=mat('Lapel','373742')
shirt=mat('Shirt','48454a');tie=mat('Satin','635963',.38);shoe=mat('Leather','201f25',.36)
trim=mat('Button','575057',.32,.42);navy=mat('Navy','19273e');thread=mat('Thread','afcce0')
def mesh(n,v,f,m,p):
 data=bpy.data.meshes.new(n);data.from_pydata(v,[],f);data.update()
 o=bpy.data.objects.new(n,data);S.collection.objects.link(o);o.parent=p
 data.materials.append(m);data.polygons.foreach_set('use_smooth',[True]*len(f))
 return o
def ball(n,loc,scale,m,p,rot=0):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=16)
 o=bpy.context.object;o.name=n;o.parent=p;o.location=loc;o.scale=scale;o.rotation_euler.y=rot
 o.data.materials.append(m)
 for f in o.data.polygons:f.use_smooth=True
 return o
def tube(n,pts,r,m,p,squash=1):
 c=bpy.data.curves.new(n,'CURVE');c.dimensions='3D';c.resolution_u=5;c.bevel_depth=r;c.bevel_resolution=3;c.use_fill_caps=True
 sp=c.splines.new('BEZIER');sp.bezier_points.add(len(pts)-1)
 for b,pt in zip(sp.bezier_points,pts):
  b.co=pt[:3];b.handle_left_type=b.handle_right_type='AUTO';b.radius=pt[3] if len(pt)>3 else 1
 o=bpy.data.objects.new(n,c);S.collection.objects.link(o);o.parent=p;c.materials.append(m)
 return o
def grid(n,fn,N,M,m,p):
 v=[fn(2*pi*i/N,j/M) for j in range(M+1) for i in range(N)]
 f=[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(M) for i in range(N)]
 return mesh(n,v,f,m,p)
def rings(n,rows,m,p=body):
 def g(a,t):
  z,x,y,w,d=rows[round(t*(len(rows)-1))]
  return (x+w*sin(a),y-d*cos(a),z)
 o=grid(n,g,36,len(rows)-1,m,p)
 mod=o.modifiers.new('Smooth','SUBSURF');mod.levels=2;mod.render_levels=2
 return o
def panel(n,pts,m,p=body):
 o=mesh(n,pts,[tuple(range(len(pts)))],m,p)
 sol=o.modifiers.new('Thickness','SOLIDIFY');sol.thickness=.025
 b=o.modifiers.new('Edge','BEVEL');b.width=.011;b.segments=3
 return o
def G(x,z,w,h):return exp(-((x/w)**2+(z/h)**2))
def radius(z):
 t=sqrt(max(.000001,1-(z/1.055)**2))
 return .913*t**.78*(1-.18*max(0,-z)),.816*t**.74
def sculpt(x,z):
 q=abs(x)
 return (.145*G(x,z+.075,.114,.31)+.152*G(x,z+.243,.139,.109)+.083*G(q-.116,z+.27,.075,.061)
  +.044*G(x,z+.465,.34,.15)+.061*G(x,z+.81,.35,.17)+.051*G(q-.47,z+.185,.235,.179)
  +.046*G(q-.32,z-.16,.23,.09)-.047*G(q-.34,z-.005,.23,.115))
def fy(x,z):
 w,d=radius(z)
 return -d*max(.001,1-abs(x/w)**2.35)**.5-sculpt(x,z)
def face(a,t):
 z=-1.055*cos(pi*t);w,d=radius(z);x=w*sin(a)
 return (x,fy(x,z) if cos(a)>0 else -d*cos(a),z)
faceobj=grid('Face',face,144,104,skin,head)
faceobj.shape_key_add(name='Basis')
for n in ['JawWidth','NoseDepth','Cheeks']:
 key=faceobj.shape_key_add(name=n);key.slider_min=-1
 for v in key.data:
  x,y,z=v.co
  if n=='JawWidth':v.co.x+=.145*x*G(z+.66,0,.285,1)
  elif n=='NoseDepth':v.co.y-=.065*G(x,z+.2,.14,.19) if y<0 else 0
  elif y<0:v.co.y-=.045*G(abs(x)-.54,z+.23,.19,.155)
def line(n,xzr,r,m,p,offset=.008):
 return tube(n,[(x,fy(x,z)-offset,z,b) for x,z,b in xzr],r,m,p)
for s in [-1,1]:
 ball('Ear',(s*.866,0,-.116),(.162,.124,.262),skin,head,s*.16)
 ball('Concha',(s*.918,-.098,-.115),(.066,.03,.146),warm,head,s*.16)
 tube('Fold',[(s*.885,-.125,-.16,.5),(s*.95,-.133,-.049,1),(s*.922,-.126,-.007,.4)],.023,skin,head)
 ball('Nostril',(s*.099,fy(.099,-.299)-.008,-.299),(.038,.013,.017),dark,head,s*.16)
 eye=group('Eye'+str(s),head,(s*.351,-.767,.006))
 # sculpted almond-shaped sclera
 def lens(a,t):
  x=.212*cos(a)*t;z=.102*sin(a)*t+.019*s*x
  return (x,.125*s*x-.066*(1-t*t)+.06*s*x,z)
 grid('Sclera',lens,48,10,white,eye)
 for name,y,r,ma in [('Limbus',-.065,.094,black),('Iris',-.073,.081,iris),('Pupil',-.084,.056,black)]:
  ball(name,(-s*.012,y,0),(r,.018,r),ma,eye)
 ball('Spark',(-.036,-.104,.036),(.022,.008,.022),glint,eye)
 ball('SparkSmall',(.027,-.102,-.036),(.008,.006,.008),glint,eye)
 for side in (-1,1):
  pts=[]
  for i in range(9):
   a=i*pi/8;x=.213*cos(a)
   pts.append((x,.185*s*x-.008,.101*side*sin(a)+s*.019*x,.28+.72*sin(a)**.5))
  tube('Lid',pts,.029 if side==1 else .018,skin,eye)
  if side==1:tube('Lash',[(x,y-.021,z-.009,b) for x,y,z,b in pts],.013,brown,eye)
 brow=group('Brow'+str(s),head)
 line('BrowArc',[(s*x,z+(s*.014),b) for x,z,b in [(.114,.184,.18),(.197,.202,.94),(.36,.242,1),(.48,.243,.75),(.611,.191,.08)]],.054,brown,brow,.026)
 for j in range(6):
  x=.146+j*.049;z=.2+.04*sin(j*.39)+s*.014
  line('BrowHair',[(s*x,z-.028,.2),(s*(x+.021),z+.009,1),(s*(x+.06),z+.036,.1)],.007,highlight,brow,.075)
 line('Stache',[(s*x,z,b) for x,z,b in [(.005,-.395,.46),(.09,-.403,1),(.204,-.437,.86),(.285,-.494,.53),(.315,-.56,.04)]],.054,brown,beard,.03)
 for j in range(4):
  x=.04+.05*j;z=-.392-.023*j
  line('StacheHair',[(s*x,z+.024,.15),(s*(x+.037),z-.006,1),(s*(x+.067),z-.04,.08)],.005,highlight,beard,.066)
mouth=group('Mouth',head)
for z,r,m in [(-.484,.034,lip),(-.535,.039,lip),(-.511,.009,dark)]:
 line('Lip',[(i*.027,z+(abs(i)/10)**2*(-.493-z),.06+.94*(1-(i/10)**2)) for i in range(-10,11)],r,m,mouth,.026 if m==lip else .061)
line('SoulPatch',[(-.095,-.63,.02),(0,-.63,1),(.095,-.63,.02)],.035,brown,beard)
def jaw(a,t):
 z=-1.055+(1.00-.734*max(0,cos(a))**.45-.96*max(0,-cos(a))**.52)*t
 x,y,z=face(a,acos(-z/1.055)/pi)
 return (x*1.013,y*1.016,z-.006)
grid('JawBeard',jaw,128,24,brown,beard)

def cap(a,t):
 start=-.27+.87*max(0,cos(a))**.45
 x,y,z=face(a,acos(-start/1.055)/pi*(1-t)+t)
 return (x*1.044,y*1.05,z+.007)
grid('HairBase',cap,80,30,brown,hair)
for j in range(13):
 u=(j-6)/6
 x=.626*u
 pts=[(x,-.564+.145*u*u,.619-.106*u*u,.53),(x+.118,-.536+.116*u*u,.80-.15*u*u,.95),
 (x*.94+.021,-.251,1.018-.246*u*u,1),(x*.79-.058,.16,1.072-.209*u*u,.85),(x*.67-.1,.552,.734-.08*u*u,.16)]
 tube('Lock',pts,.153,brown,hair)
 for shift in [-.034,.014]:
  tube('Groove',[(a+shift,b-.094*r,c+.122*r,r*.82) for a,b,c,r in pts],.012,highlight,hair)
def beanie(a,t):
 q= (pi/2)*t
 return (1.002*sin(a)*cos(q)**.76,-.913*cos(a)*cos(q)**.76,.11+.25*cos(a)*(1-t)+1.146*sin(q))
grid('Knit',beanie,112,38,navy,hat)
for t in [.015,.048,.095]:
 tube('Hem',[(*beanie(i*pi/32,t),1) for i in range(65)],.02,navy,hat)
for j in range(3):
 for sign in [-1,1]:
  pts=[]
  for i in range(81):
   t=i/80;a=j*2*pi/3+t*2.094+.115*sin(8*pi*t)
   x,y,z=beanie(a,.26+sign*.076*(1-cos(8*pi*t))*.57+.032*sin(2*pi*t))
   pts.append((x*1.013,y*1.013,z+.008,.68+.31*cos(8*pi*t)))
  tube('Embroidery',pts,.017,thread,hat)
  pts=[]
  for i in range(40):
   t=i/39;a=j*2*pi/3+t*2.094
   x,y,z=beanie(a,.26+sign*.151*sin(pi*t)+.032*sin(2*pi*t))
   pts.append((x*1.013,y*1.013,z+.008,.15+.85*sin(pi*t)))
  tube('Border',pts,.011,thread,hat)
for s in [-1,1]:
 ball('Earbud',(s*.951,-.145,-.113),(.074,.064,.073),glint,hat)
 tube('Stem',[(s*.965,-.159,-.116),(s*.974,-.143,-.25)],.033,glint,hat)
# suit
ball('Neck',(0,0,2.669),(.32,.321,.345),skin,body)
ball('ShirtBase',(0,-.061,2.35),(.395,.359,.23),shirt,body)
rings('Jacket',[(1.12,0,0,.01,.01),(1.13,0,0,.551,.35),(1.19,0,0,.57,.353),(1.66,0,0,.482,.343),(2.28,0,0,.642,.374),(2.433,0,0,.625,.334),(2.551,0,0,.311,.25),(2.56,0,0,.05,.05)],suit)
panel('Bib',[(-.296,-.368,2.49),(0,-.396,1.654),(.296,-.368,2.49)],shirt)
for s in (-1,1):
 def top(n,ps,m):panel(n,[(s*x,y,z) for x,y,z in ps],m)
 top('Collar',[(.0,-.386,2.447),(.153,-.419,2.269),(.3,-.331,2.477),(.237,-.297,2.56)],shirt)
 top('Lapel',[(.263,-.346,2.535),(.488,-.319,2.381),(.343,-.37,2.293),(.432,-.362,2.248),(-.012,-.431,1.61)],lapel)
 top('Pocket',[(.255,-.322,1.45),(.493,-.215,1.527),(.495,-.218,1.6),(.254,-.324,1.531)],lapel)
 rings('Sleeve',[(1.33,s*.693,.0,.13,.14),(1.39,s*.691,.0,.148,.166),(1.91,s*.668,.041,.161,.181),(2.3,s*.582,.032,.205,.211),(2.434,s*.532,.038,.128,.139),(2.45,s*.49,.04,.01,.01)],suit)
 ball('Cuff',(s*.692,0,1.344),(.131,.151,.064),shirt,body)
 ball('Hand',(s*.69,0,1.18),(.132,.137,.2),skin,body)
 ball('Thumb',(s*.615,-.107,1.204),(.066,.061,.118),skin,body,s*.31)
 rings('Leg',[(.202,s*.301,0,.181,.178),(.26,s*.303,0,.222,.223),(.35,s*.304,.02,.218,.204),(.64,s*.279,0,.207,.207),(1.27,s*.242,0,.273,.302),(1.354,s*.241,0,.235,.251)],pants)
 ball('Boot',(s*.306,-.088,.174),(.242,.371,.159),shoe,body)
 ball('Sole',(s*.306,-.099,.071),(.253,.383,.07),black,body)
 for z in [1.32,1.59]:
  if s==1:ball('Button',(0,-.368,z),(.041,.019,.041),trim,body)
panel('Tie',[(-.058,-.398,2.389),(-.106,-.44,1.915),(0,-.44,1.79),(.106,-.44,1.915),(.058,-.398,2.389)],tie)
rings('Knot',[(2.29,0,-.434,.048,.03),(2.32,0,-.434,.063,.042),(2.437,0,-.429,.117,.045),(2.45,0,-.429,.08,.033)],tie)
# Bake procedural curves and tailoring modifiers for glTF
bpy.ops.object.select_all(action='DESELECT')
for o in list(S.objects):
 if o.type=='CURVE' or len(o.modifiers):o.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.object.convert(target='MESH')
# Merge static parts within each controller
for parent in [hair,hat,beard,body,mouth,head]+[o for o in S.objects if o.type=='EMPTY' and o.name.startswith(('Brow','Eye'))]:
 items=[o for o in parent.children if o.type=='MESH' and o!=faceobj]
 if len(items)<2:continue
 bpy.ops.object.select_all(action='DESELECT')
 for o in items:o.select_set(True)
 bpy.context.view_layer.objects.active=items[0]
 bpy.ops.object.join()
 o=items[0];o.name=parent.name+'Parts'
 # bake local transform
 o.data.transform(o.matrix_basis);o.matrix_basis.identity()
 from mathutils import Matrix
 o.matrix_basis=Matrix.Identity(4)
for n in ('BeardParts','HeadParts'):
 o=bpy.data.objects[n];o.shape_key_add(name='Basis')
 key=o.shape_key_add(name='JawWidth' if n=='BeardParts' else 'NoseDepth');key.slider_min=-1
 for v in key.data:
  x,y,z=v.co
  if n=='BeardParts':v.co.x+=.145*x*G(z+.66,0,.285,1)
  elif n=='HeadParts' and abs(x)<.2:v.co.y-=.065*G(x,z+.2,.14,.19)
bpy.context.preferences.filepaths.save_version=0
head.scale.x=.918
hat.scale=(.00001,)*3
bpy.ops.object.select_all(action='DESELECT')
bpy.context.view_layer.objects.active=faceobj;faceobj.select_set(True)
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  space=area.spaces.active
  space.shading.color_type='MATERIAL'
  space.region_3d.view_distance=7.6
  space.region_3d.view_location=(0,0,2.4)
  from mathutils import Quaternion
  space.region_3d.view_rotation=Quaternion((1,0,0),pi/2)
  space.overlay.show_overlays=False
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Pixart.blend'))
bpy.ops.export_scene.gltf(filepath=str(out/'Pixart.glb'),export_format='GLB',export_morph=True,export_yup=True)
