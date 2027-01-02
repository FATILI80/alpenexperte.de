# Winterweg ab der Oberen Firstalm in Blender/Cycles. Aufruf: szene.py s=.. z=.. mode=foto|pano w= h= spp= out= yaw= nick= fov=
import bpy,sys,json,math,os,time,numpy as np
from mathutils import Matrix
from PIL import Image
from scipy import ndimage as nd
A=dict(a.split('=') for a in sys.argv[1:] if '=' in a); g=lambda k,d:type(d)(A.get(k,d)); HIER=os.path.dirname(os.path.abspath(__file__)); t0=time.time()
NN=1000;NX,NZ=3000,1100;FX,FZ,FN,FS=-2409,-4230,320,30
p=np.asarray(Image.open(HIER+'/nah.png').convert('RGB')).astype(float); HN=(p[...,0]*256+p[...,1])/80+1000-NN
p=np.asarray(Image.open(HIER+'/fern.png').convert('RGB')).astype(float); HF=(p[...,0]*256+p[...,1])/20+600-NN
WA=np.asarray(Image.open(HIER+'/maske.webp').convert('RGB')).astype(float)/255; W=json.load(open(HIER+'/welt.json')); P=np.array(W['weg']); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
mc=lambda a,x,y,o=1:nd.map_coordinates(a,[y,x],order=o,mode='nearest')
hf=lambda x,z:mc(HF,(x-FX)/FS,(z-FZ)/FS)
def hm(x,z,o=1):
    r=np.minimum(np.minimum(x,z),np.minimum(NX-1-x,NZ-1-z)); k=np.clip(r/90,0,1); return mc(HN,x,z,o)*k+hf(x,z)*(1-k)
auf=lambda s:np.array([np.interp(s,L,P[:,i]) for i in(0,1)])
rs=np.random.default_rng(11); T_=[rs.standard_normal((256,256)) for _ in range(6)]
def no(x,y,i=0): return nd.map_coordinates(T_[i%6],[y%256,x%256],order=3,mode='grid-wrap',prefilter=False)*1.5
def fb(x,y,o=4,i=0): return sum(no(x*2**k+17*k,y*2**k+31*k,i+k)*.5**k for k in range(o))*.55
SEG=None
def lage(x,z): # seitlicher Abstand, Strecke, Richtung zum Weg
    bd=np.full(x.shape,1e9);la=np.zeros_like(x);lo=np.zeros_like(x)
    for q in(range(1,len(P)) if SEG is None else SEG):
        a,b=P[q-1],P[q]; d=b-a; l=np.hypot(*d); t=np.clip(((x-a[0])*d[0]+(z-a[1])*d[1])/l/l,0,1); ex=x-a[0]-d[0]*t; ez=z-a[1]-d[1]*t; e=ex*ex+ez*ez; m=e<bd; bd=np.where(m,e,bd); la=np.where(m,np.sqrt(e)*np.sign(d[0]*ez-d[1]*ex),la); lo=np.where(m,L[q-1]+l*t,lo)
    return la,lo
B=np.fromfile(HIER+'/baum.bin','<u2').reshape(-1,3)/[20,20,100]
def fein(x,z,zelle): # Schneerelief in Metern
    la,lo=lage(x,z); ka=fb(lo*.55,la*.2,3,2)*.16; a=np.abs(la)+ka; weg=1-np.clip((a-1.75)/.5,0,1); weg=weg*weg*(3-2*weg); band=lambda l:np.clip(1.6-zelle/l*4,0,1)
    d=fb(x*.16,z*.16,3,0)*.17+fb(x*.9,z*.9,3,1)*.045*band(.5)+fb(x*5,z*5,3,3)*.010*band(.12)
    ri=np.exp(-((a-2.35)/.42)**2)*(.085+.07*fb(lo*.5,la*.9,4,4)+.035*fb(lo*6,la*6,3,5)*band(.1)); d=d+ri
    # kleine Löcher von herabgefallenem Schnee
    lc=no(x*2.1,z*2.1,2); d-=np.clip(lc-1.25,0,.7)*.09*band(.25)
    w=fb(x*.35,z*.35,2,1)*.035+fb(x*3.5,z*3.5,3,3)*.008*band(.15)
    glatt=np.clip(-.15+fb(lo*.12,la*.9,3,5)*.7,0,.45); w=w+np.cos(la*2*math.pi/.048)*.0062*band(.045)*glatt
    for c,b_,t_ in((-.62,.022,.020),(-.20,.022,.020),(.72,.035,.028),(1.02,.035,.028)):
        q=(la-c-.22*no(lo*.045,np.full_like(lo,c*9),1))/b_; w-=np.exp(-q**4)*t_*band(b_*2)*np.clip(.6+no(lo*.2,np.full_like(lo,c*5),2),0,1); w+=np.exp(-((np.abs(q)-1.7)/.5)**2)*.004*band(b_)
    for q_ in range(13): # Kufenpaare
        m_=-1.45+q_*.235+.5*no(lo*.020+q_*13.7,np.full_like(lo,q_*5.3),3)+.06*no(lo*.11,np.full_like(lo,q_*3.1),4); st_=np.clip(.35+.75*no(lo*.06+q_*9.1,np.full_like(lo,q_*2.2),5),0,1)
        for k_ in(-.2,.2):
            q=(la-m_-k_)/.021; w-=np.exp(-q**4)*.0085*st_*band(.045); w+=np.exp(-((np.abs(q)-1.6)/.5)**2)*.003*st_*band(.03)
    w-=np.clip(fb(la*9.,lo*.35,3,2),-1,1)*.0035*band(.06)
    for j,(c,sw,ph,ri_) in enumerate(((1.42,.70,0,1),(-1.48,.64,.3,-1))): # Fußspuren
        q=lo/sw+ph; n=np.floor(q); hh=lambda k:np.modf(np.abs(np.sin(n*12.9898+k*78.233+j*37.7)*43758.5453))[0]; da=hh(1)>.45
        se=np.where(n%2==0,.10,-.10)+(hh(2)-.5)*.09+c+.3*no(n*.05,np.full_like(n,j*7.),3); u=(la-se)*ri_; v=((q-n)-.5)*sw+(hh(3)-.5)*.06; dr=np.where(n%2==0,.16,-.16)+(hh(4)-.5)*.2; u,v=u*np.cos(dr)-v*np.sin(dr),u*np.sin(dr)+v*np.cos(dr); v*=ri_
        br=np.where(v>.0,.052,.041)*(1-.25*np.clip(v/.15,-1,1)**2); e=(np.abs(u/br)**3.2+np.abs(v/.152)**3.2)**(1/3.2); f=1/(1+np.exp((e-1)*15)); pr=.5+.5*np.sign(np.sin(v*2*math.pi/.034)); ti=(.014+.018*hh(5))
        w-=da*band(.05)*(f*(ti+.006*pr*band(.02))-.35*ti*np.exp(-((e-1.28)/.16)**2))
    return d*(1-weg)+w*weg-.03*weg
def netz(name,X,Y,Z,mat,zu=False):
    nz,nx=X.shape; V=np.stack([X,Y,Z],-1).reshape(-1,3).astype(np.float32); i=np.arange(nx*nz).reshape(nz,nx)
    if zu: i=np.c_[i,i[:,:1]]
    F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4).astype(np.int32); m=bpy.data.meshes.new(name); m.vertices.add(len(V)); m.vertices.foreach_set('co',V.ravel()); m.loops.add(F.size); m.loops.foreach_set('vertex_index',F.ravel()); m.polygons.add(len(F)); m.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32)); m.update(calc_edges=True); m.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); m.materials.append(mat); o=bpy.data.objects.new(name,m); S.collection.objects.link(o); return o
bpy.ops.wm.open_mainfile(filepath=HIER+'/baeume.blend'); S=bpy.context.scene or bpy.data.scenes[0]
# --- Stoffe
def schneestoff(m,korn,sss):
    m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); o=n.new('ShaderNodeOutputMaterial'); b=n.new('ShaderNodeBsdfPrincipled'); l.new(b.outputs[0],o.inputs[0]); b.inputs['Base Color'].default_value=(.90,.925,.955,1); b.inputs['Roughness'].default_value=.62; b.inputs['Specular IOR Level'].default_value=.28
    if sss: b.inputs['Subsurface Weight'].default_value=.6; b.inputs['Subsurface Radius'].default_value=(.018,.026,.036); b.inputs['Subsurface Scale'].default_value=1
    c=n.new('ShaderNodeTexCoord'); q=n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=korn; q.inputs['Detail'].default_value=4; l.new(c.outputs['Object'],q.inputs['Vector']); bu=n.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.35; bu.inputs['Distance'].default_value=.008; l.new(q.outputs[0],bu.inputs['Height']); l.new(bu.outputs[0],b.inputs['Normal'])
ms=bpy.data.materials.new('schnee'); schneestoff(ms,70,False); schneestoff(bpy.data.materials['baumschnee'],30,False)
# Nadeln: feiner Reif auf der Oberseite, dunkler und weniger gelb
for m in bpy.data.materials:
    if not m.node_tree or 'twig' not in m.name: continue
    n=m.node_tree.nodes; l=m.node_tree.links
    for b in [x for x in n if x.type=='BSDF_PRINCIPLED']:
        e=b.inputs['Base Color']
        if not e.links: continue
        q=e.links[0].from_socket; hs=n.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.78; hs.inputs['Value'].default_value=.62; l.new(q,hs.inputs['Color']); ge=n.new('ShaderNodeNewGeometry'); sx=n.new('ShaderNodeSeparateXYZ'); l.new(ge.outputs['Normal'],sx.inputs[0]); te=n.new('ShaderNodeTexNoise'); te.inputs['Scale'].default_value=2.2; tc=n.new('ShaderNodeTexCoord'); l.new(tc.outputs['Object'],te.inputs['Vector'])
        ma=n.new('ShaderNodeMath'); ma.operation='MULTIPLY_ADD'; ma.inputs[1].default_value=1.; l.new(sx.outputs[2],ma.inputs[0]); l.new(te.outputs[0],ma.inputs[2]); mr=n.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.95; mr.inputs['From Max'].default_value=1.45; mr.inputs['To Max'].default_value=.55; l.new(ma.outputs[0],mr.inputs['Value']); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; l.new(mr.outputs[0],mx.inputs['Factor']); l.new(hs.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.86,.89,.93,1); l.new(mx.outputs[2],e)
# --- Kamera
FPS=24; S0,S1=34.,2505.; ss=np.arange(S0,S1+.5,1.); hs_=nd.gaussian_filter1d(hm(*np.array([auf(a) for a in ss]).T),18); ge=np.clip(-np.gradient(hs_),0,.13); vv=nd.gaussian_filter1d(10.5+ge/.13*7.,45,mode='nearest'); vv*=np.clip(.28+(ss-S0)/26,0,1)*np.clip(.22+(S1-ss)/34,0,1); tz=np.r_[0,np.cumsum(1/((vv[1:]+vv[:-1])/2))]; DAU=tz[-1]; NF=int(DAU*FPS); tt=np.arange(-60,NF+60)/FPS; sv=np.interp(tt,tz,ss)
KP=np.array([auf(a) for a in sv]); ZP=np.array([auf(a+13) for a in sv]); KP=np.stack([nd.gaussian_filter1d(KP[:,i],9,mode='nearest') for i in(0,1)],1); ZP=np.stack([nd.gaussian_filter1d(ZP[:,i],14,mode='nearest') for i in(0,1)],1)
KH=nd.gaussian_filter1d(hm(KP[:,0],KP[:,1]),12,mode='nearest')+1.45; ZH=nd.gaussian_filter1d(hm(ZP[:,0],ZP[:,1]),20,mode='nearest')+1.25
f0,f1=g('f0',0),min(g('f1',NF-1),NF-1); s=float(sv[60+(f0+f1)//2]); ca_,ce_=float(sv[60+f0]),float(sv[60+f1]); print('Strecke',round(ca_),round(ce_),'von',NF,'Dauer',round(DAU)); SEG=[q for q in range(1,len(P)) if L[q]>ca_-60 and L[q-1]<ce_+130]
x0,z0=auf(s); a0,a1=auf(s-3),auf(s+9); rich=math.atan2(a1[1]-a0[1],a1[0]-a0[0]); yaw=rich+g('yaw',0.)
# --- Gelände: Kreisgitter um die Kamera, dann 1 m, dann Ferne
fk=g('fein',1.)
sl=np.arange(max(ca_-1,1),ce_+24,.024*fk); ll=np.arange(-2.7,2.71,.0125*fk); SL,LL=np.meshgrid(sl,ll,indexing='ij'); pp=np.stack([np.interp(sl,L,P[:,i]) for i in(0,1)],1); pp=np.stack([nd.gaussian_filter1d(pp[:,i],30/fk,mode='nearest') for i in(0,1)],1); tg=np.gradient(pp,axis=0); tg/=np.hypot(*tg.T)[:,None]; X=pp[:,0,None]-tg[:,1,None]*LL; Z=pp[:,1,None]+tg[:,0,None]*LL
H=hm(X,Z)+fein(X,Z,np.full(X.shape,.0135*fk))+.004; netz('weg',X,-Z,H,ms); print('Weg',X.shape,round(time.time()-t0),flush=True)
bp=np.array([auf(a) for a in np.arange(max(0,ca_-4),min(2575,ce_+75),2.)]); b0,b1=bp.min(0)-13,bp.max(0)+13; zb=max(.08*fk,math.sqrt(np.prod(b1-b0)/1.4e6)); X,Z=np.meshgrid(np.arange(b0[0],b1[0],zb),np.arange(b0[1],b1[1],zb)); la_,lo_=lage(X,Z); H=hm(X,Z)+fein(X,Z,np.full(X.shape,zb)); H-=np.where((np.abs(la_)<2.5)&(lo_>ca_-.6)&(lo_<ce_+25.5),.09,0); netz('rand',X,-Z,H,ms); print('Rand',X.shape,round(zb,3),round(time.time()-t0),flush=True)
X,Z=np.meshgrid(np.arange(0,NX,2.),np.arange(0,NZ,2.)); inn=(X>b0[0]+2)&(X<b1[0]-2)&(Z>b0[1]+2)&(Z<b1[1]-2); H=hm(X,Z)+fb(X*.16,Z*.16,3,0)*.17-np.where(inn,1.5,0); netz('mitte',X,-Z,H,ms)
X,Z=np.meshgrid(FX+np.arange(0,(FN-1)*FS+1,11.),FZ+np.arange(0,(FN-1)*FS+1,11.)); H=mc(HF,(X-FX)/FS,(Z-FZ)/FS,3)+fb(X*.012,Z*.012,4,1)*1.6-np.where((X>40)&(Z>40)&(X<NX-40)&(Z<NZ-40),25,0)-np.where((X>0)&(Z>0)&(X<NX-1)&(Z<NZ-1),.6,0)
# Ferne: Schnee, Fels an Steilhängen
mf=bpy.data.materials.new('ferne'); schneestoff(mf,.02,False); n=mf.node_tree.nodes; l=mf.node_tree.links; b=[q for q in n if q.type=='BSDF_PRINCIPLED'][0]; ge=n.new('ShaderNodeNewGeometry'); sx=n.new('ShaderNodeSeparateXYZ'); l.new(ge.outputs['True Normal'],sx.inputs[0]); tx=n.new('ShaderNodeTexNoise'); tx.inputs['Scale'].default_value=.02; tx.inputs['Detail'].default_value=9; tc=n.new('ShaderNodeTexCoord'); l.new(tc.outputs['Object'],tx.inputs['Vector']); ad=n.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.5; l.new(tx.outputs[0],ad.inputs[0]); l.new(sx.outputs[2],ad.inputs[2]); mr=n.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.80; mr.inputs['From Max'].default_value=.95; l.new(ad.outputs[0],mr.inputs['Value']); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; l.new(mr.outputs[0],mx.inputs['Factor']); mx.inputs[6].default_value=(.16,.15,.145,1); mx.inputs[7].default_value=(.90,.925,.955,1); l.new(mx.outputs[2],b.inputs['Base Color'])
netz('ferne',X,-Z,H,mf)
# --- Bäume als Instanzen
rb=np.random.default_rng(2); wp=np.array([auf(a) for a in np.arange(0,2578,.5)]); from scipy.spatial import cKDTree as KD; dm,im_=KD(wp).query(B[:,:2]); soll=np.minimum(.13*B[:,2]*.95,2.7)+1.15; w_=dm<soll; ri=(B[w_,:2]-wp[im_[w_]])/np.maximum(dm[w_],.05)[:,None]; B[w_,:2]=wp[im_[w_]]+ri*soll[w_,None]; print('gerückt',int(w_.sum()),'höchstens',round(float((soll-dm)[w_].max()),1),'m')
near=np.hypot(B[:,0]-x0,B[:,1]-z0)
M=g('fern',70000); e=np.sqrt(rb.random(M*9))*4300; a=rb.random(M*9)*6.2832; fx,fz=1500+np.cos(a)*e,550+np.sin(a)*e; ok=~((fx>-4)&(fz>-4)&(fx<NX+4)&(fz<NZ+4)); fx,fz=fx[ok],fz[ok]; u=((fx-FX)/7.5).round().astype(int); v=((fz-FZ)/7.5).round().astype(int); ok=(u>=0)&(v>=0)&(u<1280)&(v<1280); fx,fz,u,v=fx[ok],fz[ok],u[ok],v[ok]; ok=WA[v,u,0]>.5; fx,fz=fx[ok][:M],fz[ok][:M]
alle=np.r_[B,np.c_[fx,fz,16+rb.random(len(fx))*14]]; d=np.r_[near,np.full(len(fx),9e3)]; y=hm(alle[:,0],alle[:,1]); hoehe=alle[:,2]; typ=np.where(hoehe>11,rb.integers(0,3,len(alle)),3+rb.integers(0,3,len(alle))); typ=np.where((hoehe>24)&(typ!=0)&(rb.random(len(alle))<.6),0,typ)
from scipy.spatial import cKDTree
nb=cKDTree(alle[:,:2]); za=np.array([len(q) for q in nb.query_ball_point(alle[:len(B),:2],7.)]); frei=za<=5; print('Nachbarn',np.percentile(za,[5,20,50,80])); typ[:len(B)]=np.where(frei&(hoehe[:len(B)]<19),3+rb.integers(0,2,len(B)),typ[:len(B)]); print('freistehend',int(frei.sum()))
NM=['fir_tree_01_a','fir_tree_01_b','fir_tree_01_c','fir_sapling_medium_a','fir_sapling_medium_b','fir_sapling_medium_c']; nah=np.r_[dm<g('lod',48.),np.zeros(len(fx),bool)]; zweit=rb.random(len(alle))<.5; kipp=rb.normal(0,.022,(len(alle),2)); dreh=rb.random(len(alle))*6.283; breit=np.clip(rb.normal(1,.11,len(alle)),.78,1.28)
def streu(k,lod,zw):
    w=(typ==k)&(nah if lod==0 else ~nah)&(zweit==zw); n_=int(w.sum()); 
    if not n_: return
    me=bpy.data.meshes.new(f'p{k}{lod}{int(zw)}'); me.vertices.add(n_); me.vertices.foreach_set('co',np.c_[alle[w,0],-alle[w,1],y[w]-.25].astype(np.float32).ravel()); o=bpy.data.objects.new(me.name,me); S.collection.objects.link(o); ob=bpy.data.objects[NM[k]+f'_LOD{lod}']; sn=bpy.data.objects[NM[k]+('_schnee' if lod==0 else '_schnee1')+('B' if zw else '')]; hz=ob.dimensions.z or 1
    q=(hoehe[w]/hz).astype(np.float32); a=me.attributes.new('sk','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.c_[q*breit[w],q*breit[w],q].astype(np.float32).ravel()); a=me.attributes.new('dr','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.c_[kipp[w],dreh[w]].astype(np.float32).ravel())
    t=bpy.data.node_groups.new('streu'+me.name,'GeometryNodeTree'); t.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); t.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry'); N_=t.nodes.new; gi=N_('NodeGroupInput'); go=N_('NodeGroupOutput'); ip=N_('GeometryNodeInstanceOnPoints'); jo=N_('GeometryNodeJoinGeometry'); mp=N_('GeometryNodeMeshToPoints'); t.links.new(gi.outputs[0],mp.inputs[0])
    for q in(ob,sn): oi=N_('GeometryNodeObjectInfo'); oi.inputs['Object'].default_value=q; t.links.new(oi.outputs['Geometry'],jo.inputs[0])
    gi_=N_('GeometryNodeGeometryToInstance'); t.links.new(jo.outputs[0],gi_.inputs[0]); t.links.new(mp.outputs[0],ip.inputs['Points']); t.links.new(gi_.outputs[0],ip.inputs['Instance'])
    na=[N_('GeometryNodeInputNamedAttribute') for _ in range(2)]
    for q,nm in zip(na,('sk','dr')): q.data_type='FLOAT_VECTOR'; q.inputs['Name'].default_value=nm
    t.links.new(na[0].outputs['Attribute'],ip.inputs['Scale']); er=N_('FunctionNodeEulerToRotation'); t.links.new(na[1].outputs['Attribute'],er.inputs[0]); t.links.new(er.outputs[0],ip.inputs['Rotation']); t.links.new(ip.outputs[0],go.inputs[0]); mo=o.modifiers.new('s','NODES'); mo.node_group=t; print(NM[k],lod,n_,flush=True)
for k in range(6):
    for lod in(0,1):
        for zw in(False,True): streu(k,lod,zw)
# Ungenutztes weg
benutzt={m.node_group for o in S.collection.objects for m in o.modifiers}; halt={q.inputs['Object'].default_value for t in benutzt if t for q in t.nodes if q.type=='OBJECT_INFO'}
for o in list(bpy.data.objects):
    if o.users_collection==() and o not in halt: bpy.data.objects.remove(o)
bpy.data.orphans_purge(do_recursive=True)
S.render.threads_mode='FIXED'; S.render.threads=os.cpu_count()
# --- Häuser: Maße aus OSM und Oberflächenmodell, Gestaltung frei
def stoff(n_,f,r_=.8):
    m=bpy.data.materials.new(n_); m.use_nodes=True; b=[q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'][0]; b.inputs['Base Color'].default_value=(*f,1); b.inputs['Roughness'].default_value=r_; return m
holz=stoff('holz',(.030,.019,.013)); putz=stoff('putz',(.62,.58,.50)); glas=stoff('glas',(.02,.025,.03),.08); rahmen=stoff('rahmen',(.7,.68,.62)); laden=stoff('laden',(.018,.06,.035)); MM=[holz,putz,glas,rahmen,ms,laden]
n=holz.node_tree.nodes; l=holz.node_tree.links; b=[q for q in n if q.type=='BSDF_PRINCIPLED'][0]; tc=n.new('ShaderNodeTexCoord'); wv=n.new('ShaderNodeTexWave'); wv.bands_direction='Z'; wv.inputs['Scale'].default_value=1.9; wv.inputs['Distortion'].default_value=.4; l.new(tc.outputs['Object'],wv.inputs['Vector']); bu=n.new('ShaderNodeBump'); bu.inputs['Distance'].default_value=.03; l.new(wv.outputs[1],bu.inputs['Height']); l.new(bu.outputs[0],b.inputs['Normal'])
V=[];F=[];FM=[]
def eck(Q,m): i=len(V); V.extend(Q); F.append(tuple(range(i,i+len(Q)))); FM.append(m)
for cx,cz,a,l_,b_,tr,fi,gr in W['haus']:
    ca,sa=math.cos(a),math.sin(a); y=float(hm(np.array([cx]),np.array([cz]))[0])-.4; O=lambda i,j,h:(cx+ca*i-sa*j,-(cz+sa*i+ca*j),y+h); X_,Z_=l_/2,b_/2; t=tr+.4; f_=fi+.4; so=2.9 if l_>17 else 0
    for (i0,j0,i1,j1) in((-X_,-Z_,X_,-Z_),(X_,-Z_,X_,Z_),(X_,Z_,-X_,Z_),(-X_,Z_,-X_,-Z_)):
        for h0,h1,m in([(0,so,1),(so,t,0)] if so and t>so+1 else [(0,t,0)]): eck([O(i0,j0,h0),O(i1,j1,h0),O(i1,j1,h1),O(i0,j0,h1)],m)
        w_=math.hypot(i1-i0,j1-j0); nx,nj=(j1-j0)/w_,-(i1-i0)/w_; k_=int(w_/3.2)
        for q in range(k_):
            for h in([1.25,4.0] if so and t>5 else [1.3]):
                if h+1.2>t-.2: continue
                u=(q+.5)/k_
                for br_,ho,da,m in((.62,.72,.03,3),(.5,.6,.05,2)):
                    if m==3:
                        for vz in(-1,1):
                            c2=(i0+(i1-i0)*u+nx*.04+(i1-i0)/w_*vz*1.0,j0+(j1-j0)*u+nj*.04+(j1-j0)/w_*vz*1.0); d2=((i1-i0)/w_*.34,(j1-j0)/w_*.34); eck([O(c2[0]-d2[0],c2[1]-d2[1],h+.6-ho),O(c2[0]+d2[0],c2[1]+d2[1],h+.6-ho),O(c2[0]+d2[0],c2[1]+d2[1],h+.6+ho),O(c2[0]-d2[0],c2[1]-d2[1],h+.6+ho)],5)
                    c_=(i0+(i1-i0)*u+nx*da,j0+(j1-j0)*u+nj*da); d_=((i1-i0)/w_*br_,(j1-j0)/w_*br_); eck([O(c_[0]-d_[0],c_[1]-d_[1],h+.6-ho),O(c_[0]+d_[0],c_[1]+d_[1],h+.6-ho),O(c_[0]+d_[0],c_[1]+d_[1],h+.6+ho),O(c_[0]-d_[0],c_[1]-d_[1],h+.6+ho)],m)
    for e_ in(-1,1): eck([O(e_*X_,-Z_,t),O(e_*X_,Z_,t),O(e_*X_,0,f_)],0)
    u=1.; k_=(f_-t)/Z_; yu=t-k_*u
    for h,m in((.02,0),(.5,4)): 
        for e_ in(-1,1): eck([O(-X_-u,e_*(Z_+u),yu+h),O(X_+u,e_*(Z_+u),yu+h),O(X_+u,0,f_+h),O(-X_-u,0,f_+h)],m)
    for e_ in(-1,1):
        eck([O(-X_-u,e_*(Z_+u),yu),O(X_+u,e_*(Z_+u),yu),O(X_+u,e_*(Z_+u),yu+.5),O(-X_-u,e_*(Z_+u),yu+.5)],4)
        for g_ in(-1,1): eck([O(g_*(X_+u),e_*(Z_+u),yu),O(g_*(X_+u),0,f_),O(g_*(X_+u),0,f_+.5),O(g_*(X_+u),e_*(Z_+u),yu+.5)],4)
me=bpy.data.meshes.new('haus'); me.from_pydata(V,[],F); [me.materials.append(m) for m in MM]; me.polygons.foreach_set('material_index',FM); S.collection.objects.link(bpy.data.objects.new('haus',me))
# --- Himmel und Sonne, 2. Januar, MEZ
st=g('z',12.5); de=math.radians(-22.95); br=math.radians(47.67); hw=(st-12-(15-11.854)/15-.067)*math.pi/12; hh=math.asin(math.sin(br)*math.sin(de)+math.cos(br)*math.cos(de)*math.cos(hw)); az=math.atan2(math.sin(hw),math.cos(hw)*math.sin(br)-math.tan(de)*math.cos(br))+math.pi; print('Sonne',round(math.degrees(hh),1),round(math.degrees(az)))
wo=bpy.data.worlds.new('himmel'); S.world=wo; wo.use_nodes=True; n=wo.node_tree.nodes; l=wo.node_tree.links; n.clear(); o=n.new('ShaderNodeOutputWorld'); bg=n.new('ShaderNodeBackground'); sk=n.new('ShaderNodeTexSky'); sk.sky_type='MULTIPLE_SCATTERING'; sk.sun_elevation=hh; sk.sun_rotation=az; sk.sun_disc=True; sk.altitude=1375; l.new(sk.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=g('hell',.1); l.new(bg.outputs[0],o.inputs[0])
# --- Bild
c=bpy.data.cameras.new('k'); k=bpy.data.objects.new('k',c); S.collection.objects.link(k); S.camera=k; y0=float(hm(np.array([x0]),np.array([z0]))[0])+1.68; ni=g('nick',0.); v=(math.cos(yaw)*math.cos(ni),-math.sin(yaw)*math.cos(ni),math.sin(ni)); from mathutils import Vector
c.clip_end=20000; c.clip_start=g('clip',.05); c.sensor_fit='VERTICAL'; c.angle=math.radians(g('fov',64.)); k.rotation_mode='QUATERNION'; alt=None
for f in range(f0-1,f1+2):
    a=60+f; p=Vector((KP[a,0],-KP[a,1],KH[a])); z_=Vector((ZP[a,0],-ZP[a,1],ZH[a])); q=(z_-p).to_track_quat('-Z','Y'); 
    if alt and q.dot(alt)<0: q=-q
    alt=q; k.location=p; k.rotation_quaternion=q; k.keyframe_insert('location',frame=f+1); k.keyframe_insert('rotation_quaternion',frame=f+1)
S.render.engine='CYCLES'; C=S.cycles; C.device='CPU'; C.samples=g('spp',32); C.use_adaptive_sampling=True; C.adaptive_threshold=g('schwelle',.05); C.use_denoising=True; C.denoiser='OPENIMAGEDENOISE'; C.denoising_prefilter='FAST'; C.use_animated_seed=True; C.max_bounces=g('mb_',3); C.diffuse_bounces=2; C.glossy_bounces=1; C.transparent_max_bounces=g('tb',8); C.transmission_bounces=1; C.sample_clamp_indirect=5; S.render.resolution_x=g('w',720); S.render.resolution_y=g('h',1280); S.render.resolution_percentage=100; S.render.use_persistent_data=True; S.render.use_motion_blur=g('mb',1)>0; S.render.motion_blur_shutter=.35
S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=g('ev',-.7); S.render.fps=FPS
S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=96; AUS=os.path.abspath(g('out','bilder')); os.makedirs(AUS,exist_ok=True); GR=g('grenze',9000.)
for f in range(f0,f1+1,g('schritt',1)):
    S.frame_set(f+1); S.render.filepath=f'{AUS}/f{f:04d}.jpg'; t1=time.time(); bpy.ops.render.render(write_still=True); print('BILD',f,round(time.time()-t1,1),round(time.time()-t0),flush=True)
    if time.time()-t0>GR: print('ABBRUCH Zeit'); break
