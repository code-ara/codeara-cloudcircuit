"""Camera fit (photogrammetry) used to recover the original lab camera and wire layout from screenshots.
Model = the one in Circuit.dc.html: eye = target + d*(cos p sin y, sin p, cos p cos y); y-up; screen X = cx + f*vx/-vz.
Give 4 chip-top corners (world +-2, y=T=.64) and 4 die-top corners (+-b, y=D) as pixel coords, in the order given by CHIP/DIE.
Then unproject any traced wire corners onto the wire plane y=.16 with unproject()."""
import numpy as np
from scipy.optimize import least_squares
CX, CY, T = 473, 245, .64           # principal point (canvas centre in the screenshot), chip-top height
def proj(q, P):
    f, y, p, d, tx, tz = q[:6]
    B = np.array([np.cos(p)*np.sin(y), np.sin(p), np.cos(p)*np.cos(y)]); R = np.array([np.cos(y), 0, -np.sin(y)]); U = np.cross(B, R)
    e = np.array([tx, 0, tz]) + d*B; v = np.asarray(P) - e
    return np.array([CX + f*(v@R)/-(v@B), CY - f*(v@U)/-(v@B)])
def fit(chip_px, die_px, corners=((-2,-2),(2,-2),(2,2),(-2,2)), start=(1000,2.4,1.2,22,0,0,1.12,.86)):
    def res(q):
        b, D = q[6], q[7]; r = []
        for i in range(4):
            x, z = corners[i]; r += list(proj(q, (x, T, z)) - chip_px[i]); r += list(proj(q, (x*b/2, D, z*b/2)) - die_px[i])
        return np.array(r)
    return least_squares(res, start).x
def unproject(q, u, v, yc=.16):
    f, y, p, d, tx, tz = q[:6]
    B = np.array([np.cos(p)*np.sin(y), np.sin(p), np.cos(p)*np.cos(y)]); R = np.array([np.cos(y), 0, -np.sin(y)]); U = np.cross(B, R)
    e = np.array([tx, 0, tz]) + d*B; r = R*(u-CX)/f - U*(v-CY)/f - B; t = (yc-e[1])/r[1]; P = e + t*r
    return [round(float(P[0]), 2), round(float(P[2]), 2)]
