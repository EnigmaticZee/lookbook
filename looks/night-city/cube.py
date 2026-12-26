"""Writes 'red and blue.cube', the film's color change, from the same table as film.py lutfn. Free."""
import numpy as np, cv2
from pathlib import Path
F=np.float32
def lutfn(x):
    h=cv2.cvtColor(x.reshape(1,-1,3).astype(F),cv2.COLOR_RGB2HSV)[0]; hh,s,v=h[:,0],h[:,1],h[:,2]
    nh=np.interp(hh,[0,12,22,60,140,160,195,215,250,300,325,340,360],[356,356,205,205,202,200,205,212,216,222,350,354,356]).astype(F)
    ns=s*np.interp(hh,[0,8,22,70,140,170,200,250,285,320,338,360],[1.12,1,.42,.4,.62,.86,.95,.9,.55,.8,1.08,1.12]).astype(F)
    skin=((hh<22)|(hh>345))&(s<.5); ns=np.where(skin,s*.55,ns); nh=np.where(skin,np.where(s<.36,212,352),nh)
    return cv2.cvtColor(np.stack([nh,np.clip(ns,0,.94),v],-1)[None].astype(F),cv2.COLOR_HSV2RGB)[0]
g=np.linspace(0,1,33,dtype=F); b,gg,r=np.meshgrid(g,g,g,indexing='ij'); o=lutfn(np.stack([r,gg,b],-1).reshape(-1,3))
Path(__file__).with_name('red and blue.cube').write_text('TITLE "Red and blue"\nLUT_3D_SIZE 33\n'+'\n'.join('%.6f %.6f %.6f'%tuple(x) for x in o)+'\n')
