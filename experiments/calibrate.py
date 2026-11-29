"""Bounded, dependency-free calibration; not a physical correlation test."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import atan2
import json


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def cross(a, b):
    return a[0]*b[1]-a[1]*b[0]


def points_on(a, b, c, d):
    """Exact intersections including collinear overlap endpoints."""
    u, v, w = sub(b, a), sub(d, c), sub(c, a)
    det = cross(u, v)
    if det:
        t, s = cross(w, v)/det, cross(w, u)/det
        return {tuple(x+t*y for x, y in zip(a, u))} if 0 <= t <= 1 and 0 <= s <= 1 else set()
    if cross(w, u):
        return set()
    return {p for p in (a,b,c,d) if all(min(x,y)<=z<=max(x,y) for x,y,z in zip(a,b,p)) and all(min(x,y)<=z<=max(x,y) for x,y,z in zip(c,d,p))}


def planar(segments):
    if not 1 <= len(segments) <= 128:
        raise ValueError('calibration segment limit')
    seg = [(tuple(map(F,a)),tuple(map(F,b))) for a,b in segments]
    if any(a==b for a,b in seg):
        raise ValueError('zero-length edge')
    cuts = [set(s) for s in seg]
    for i,j in combinations(range(len(seg)),2):
        p = points_on(*seg[i],*seg[j]); cuts[i].update(p); cuts[j].update(p)
    adj = {}
    for cut in cuts:
        ordered = sorted(cut)
        for a,b in zip(ordered,ordered[1:]):
            adj.setdefault(a,set()).add(b); adj.setdefault(b,set()).add(a)
    order = {a:sorted(ns,key=lambda b:atan2(b[1]-a[1],b[0]-a[0])) for a,ns in adj.items()}
    seen, faces = set(), []
    for a,ns in order.items():
        for b in ns:
            if (a,b) in seen:
                continue
            face=[]; u,v=a,b
            while (u,v) not in seen:
                seen.add((u,v)); face.append(u)
                ws=order[v]; u,v=v,ws[(ws.index(u)-1)%len(ws)]
            area2=sum(cross(p,q) for p,q in zip(face,face[1:]+face[:1]))
            if area2>0:
                corners=sum(cross(sub(p,face[i-1]),sub(face[(i+1)%len(face)],p))!=0 for i,p in enumerate(face))
                faces.append(corners)
    remaining=set(adj); components=0
    while remaining:
        components+=1; todo=[remaining.pop()]
        while todo:
            for p in adj[todo.pop()] & remaining:
                remaining.remove(p); todo.append(p)
    v=len(adj); e=sum(map(len,adj.values()))//2
    return {'vertices':v,'edges':e,'components':components,'bounded_faces_euler':e-v+components,'positive_face_walks':len(faces),'face_corner_counts':dict(sorted(Counter(faces).items()))}


def bhauma():
    # y increases downward; x units are half a level's base width.
    # Cartesian physical coordinates: (x/10, sqrt(3)*y/10) for base length 1.
    s=[((0,0),(-5,5)),((0,0),(5,5))]
    s += [((-i,i),(i,i)) for i in range(1,6)]
    s += [((-1,1),(1,3)),((1,1),(-1,3)),((-2,2),(-1,3)),((2,2),(1,3)),((-3,3),(0,5)),((3,3),(0,5)),((-4,4),(-3,5)),((4,4),(3,5)),((0,3),(-3,5)),((0,3),(3,5))]
    return s


def sarvatobhadra():
    # Unnumbered grid in Gupta fig. 9; not a completed magic arrangement.
    s=[((i,0),(i,4)) for i in range(5)]+[((0,i),(4,i)) for i in range(5)]
    for i in range(4):
        for j in range(4):
            s.extend([((i,j),(i+1,j+1)),((i,j+1),(i+1,j))])
    return s


def cube(n):
    if not 1<=n<=8:
        raise ValueError('subdivision limit')
    faces=[]
    for axis in range(3):
        for side in (0,n):
            for i in range(n):
                for j in range(n):
                    f=[]
                    for a,b in ((i,j),(i+1,j),(i+1,j+1),(i,j+1)):
                        p=[a,b]; p.insert(axis,side); f.append(tuple(p))
                    faces.append(f)
    edges=Counter(tuple(sorted((a,b))) for f in faces for a,b in zip(f,f[1:]+f[:1]))
    deg=Counter(p for e in edges for p in e)
    return {'n':n,'panels':len(faces),'vertices':len(deg),'edges':len(edges),'euler':len(deg)-len(edges)+len(faces),'degree_counts':dict(sorted(Counter(deg.values()).items())),'closed_two_faces_per_edge':all(v==2 for v in edges.values()),'total_deficit':sum(4-d for d in deg.values())}


def run():
    b=planar(bhauma()); s=planar(sarvatobhadra())
    triangle=planar([((0,0),(2,0)),((2,0),(0,2)),((0,2),(0,0))])
    # Remove a source-prescribed segment; a negative calibration, not a statistical null.
    omitted=planar(bhauma()[:-1])
    meshes=[cube(n) for n in (1,2,3,4,5,8)]
    assert triangle['face_corner_counts']=={3:1}
    assert b['bounded_faces_euler']==b['positive_face_walks']==21 and b['face_corner_counts']=={3:21}
    assert s['bounded_faces_euler']==s['positive_face_walks']==64 and s['face_corner_counts']=={3:64}
    assert omitted['face_corner_counts']!={3:21}
    assert all(m['euler']==2 and m['total_deficit']==8 and m['closed_two_faces_per_edge'] for m in meshes)
    return {'protocol':'calibration-v1','bhauma':b,'sarvatobhadra_grid':s,'triangle_control':triangle,'bhauma_omitted_segment_control':omitted,'cube_meshes':meshes,'status':'passed','limitations':'Topology only; not historical intent or physical correlation.'}


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
