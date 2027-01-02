# Bäume (Poly Haven, CC0) laden, Schnee auf den Ästen berechnen, als Bibliothek speichern
import bpy,numpy as np,sys,time
from scipy import ndimage as nd
from skimage import measure
bpy.ops.wm.read_factory_settings(use_empty=True); HIER='/'.join(__file__.split('/')[:-1]) or '.'
L={'fir_tree_01':['fir_tree_01_a','fir_tree_01_b','fir_tree_01_c'],'fir_sapling_medium':['fir_sapling_medium_a','fir_sapling_medium_b','fir_sapling_medium_c']}
schnee=bpy.data.materials.new('baumschnee')
def netz(name,V,F,mat,glatt=True):
    m=bpy.data.meshes.new(name); m.vertices.add(len(V)); m.vertices.foreach_set('co',V.astype(np.float32).ravel()); k=F.shape[1]; m.loops.add(F.size); m.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); m.polygons.add(len(F)); m.polygons.foreach_set('loop_start',np.arange(0,F.size,k,dtype=np.int32)); m.update(calc_edges=True); m.polygons.foreach_set('use_smooth',np.full(len(F),glatt)); m.materials.append(mat); return m
for k,namen in L.items():
    with bpy.data.libraries.load(f'{HIER}/ph/{k}/{k}.blend') as (a,b): b.objects=[n+f'_LOD{l}' for n in namen for l in(0,1)]
    for im in bpy.data.images:
        if im.filepath and '//' in im.filepath and 'ph/' not in im.filepath: im.filepath=f'{HIER}/ph/{k}/textures/'+im.filepath.replace('\\','/').split('/')[-1]
    for n in namen:
        t=time.time(); o=bpy.data.objects[n+'_LOD0']; me=o.data; nf=len(me.polygons); c=np.empty(nf*3,np.float32); me.polygons.foreach_get('center',c); c=c.reshape(-1,3); mi=np.empty(nf,np.int32); me.polygons.foreach_get('material_index',mi)
        H=c[:,2].max(); vx=H*.0019 if 'tree' in n else H*.0033; lo=c.min(0)-.3; G=np.ceil((c.max(0)+.3-lo)/vx).astype(int); q=((c-lo)/vx).astype(int); cnt=np.bincount(np.ravel_multi_index(q.T,G),minlength=G.prod()).reshape(G)
        dicht=nd.uniform_filter(cnt.astype(np.float32),(5,5,3)); occ=dicht>(np.percentile(dicht[dicht>0],52))
        for zus,var in(('',(5,-.12)),('B',(23,.28))):
            # frei nach oben (30 cm): da bleibt Schnee liegen
            g=max(3,int(.28/vx)); ob=np.zeros_like(occ); 
            for d in range(2,g): ob[:,:,:-d]|=occ[:,:,d:]
            lieg=occ&~ob; saat,grenze=var; rng=np.random.default_rng(saat); ra=nd.gaussian_filter(rng.standard_normal(G).astype(np.float32),.16/vx); ra/=ra.std(); lieg&=ra>grenze
            r=np.hypot(*(np.mgrid[:G[0],:G[1]]*vx+lo[:2,None,None])); lieg&=(r>.18)[:,:,None]
            kl=nd.gaussian_filter(rng.standard_normal(G).astype(np.float32),.75); kl/=kl.std(); gr=nd.gaussian_filter(rng.standard_normal(G).astype(np.float32),2.6); gr/=gr.std()
            f=nd.gaussian_filter(lieg.astype(np.float32),(.95,.95,.55)); f=np.roll(f,1,2); f*=np.clip(1+.42*kl+.34*gr,.2,2)
            V,F,_,_=measure.marching_cubes(f,.27); V=V*vx+lo; 
            s=bpy.data.objects.new(n+'_schnee'+zus,netz(n+'_schnee'+zus,V,F[:,::-1],schnee)); print(n,nf,'Gitter',G,'vx',round(vx,3),'Schneeflächen',len(F),round(time.time()-t),'s',flush=True)
            f2=nd.zoom(nd.uniform_filter(f,2),.5,order=1); V,F,_,_=measure.marching_cubes(f2,.18); V=V*vx*2+lo; bpy.data.objects.new(n+'_schnee1'+zus,netz(n+'_schnee1'+zus,V,F[:,::-1],schnee))
        for l in(0,1): bpy.data.objects[n+f'_LOD{l}'].location=(0,0,0)
for o in bpy.data.objects: o.use_fake_user=True
for m in bpy.data.materials:
    if not m.node_tree: continue
    for n in m.node_tree.nodes:
        if n.type=='OUTPUT_MATERIAL' and n.inputs['Displacement'].links: m.node_tree.links.remove(n.inputs['Displacement'].links[0])
print('fehlend',[i.filepath[-40:] for i in bpy.data.images if i.source=='FILE' and not __import__('os').path.exists(bpy.path.abspath(i.filepath))]); print({m.name:[n.type for n in m.node_tree.nodes][:14] for m in bpy.data.materials if m.node_tree})
bpy.ops.wm.save_as_mainfile(filepath=HIER+'/baeume.blend',compress=False)
