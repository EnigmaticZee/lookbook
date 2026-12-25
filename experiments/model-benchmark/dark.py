"""Upgraded look, kept dark: the same three shots, relit (creator, 25 Dec 2026: wants to see it before deciding)."""
import sys; sys.path.insert(0,'../../looks')
import bench, look
L=look.get('upgraded'); O='three/pictures'; K='Repaint this exact picture with darker, more dramatic light. Same composition, same framing, same person, same pose, same clothes, same hands and the same objects in the same places. '
S={'walk':('walk__rich__t2_fix','chipped brick, iron railings, drainpipes, a parked bicycle, steps, plants in pots, a striped shop awning, loose leaves on the wet stone, steam from a grate',
     'The man walks away from us down the wet street, seen only from behind. The street lamp ahead is the one warm light: it rims his shoulders and lies in a warm path on the wet stone. The walls and doorways at both sides of the frame sink into deep black.'),
   'mug':('mug__rich__table1','a steaming pot, hanging copper pans, spice jars, a bowl of oranges, a folded newspaper with no print, a plant on the sill, cracked plaster with old green paint, a big heavy wooden table',
     'The old man sits at the big table, seen only from behind, his hand on the mug. The hanging lamp is the one warm light: a pool of it on the table, the mug and his hand. Night rain falls outside the window in cold teal. The ceiling, the corners, the cupboards at the edges and most of his back sink into deep black.'),
   'speak':('speak__rich__t1','a steaming pot, hanging copper pans, spice jars, a bowl of oranges, a folded newspaper with no print, cracked plaster with old green paint',
     'The old man sits facing us with both hands on the mug. The hanging lamp is the one warm light: it falls on his hands, his beard, the mug and the table. Outside the window night rain falls in cold teal with fine pale streaks. The corners, the ceiling and the room at the edges sink into deep black. Above his beard his face is solid black.')}
if __name__=='__main__':
    def one(k):
        f,th,sc=S[k]; m,b=L.picture(K+sc,[bench.url(f'{O}/{f}.png')],th,dark=True); bench.go(m,b,O,f'{k}__dark__t1')
    bench.many([lambda k=k: one(k) for k in S],3)
    from PIL import Image
    c=Image.new('RGB',(1800,2134))
    for i,k in enumerate(S):
        for j,n in enumerate((S[k][0],f'{k}__dark__t1')): c.paste(Image.open(f'{O}/{n}.png').convert('RGB').resize((600,1067)),(i*600,j*1067))
    c.save('/tmp/d.jpg',quality=88)
