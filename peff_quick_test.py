#!/usr/bin/env python3
"""Quick P_eff summary"""
import numpy as np
from scipy.interpolate import interp1d

R_kJmolK = 0.008314462
T = 310.15
RT = R_kJmolK * T
beta = 1.0 / RT
NM_TO_CM = 1e-7

def load_pmf(fn):
    z, f = [], []
    with open(fn) as fh:
        for line in fh:
            if line.startswith(('#','@')): continue
            p = line.split()
            if len(p)>=2: z.append(float(p[0])); f.append(float(p[1]))
    z, f = np.array(z), np.array(f)
    bulk = z > 3.5
    if bulk.sum() > 0: f -= np.mean(f[bulk])
    return z, f

def load_hum(fn):
    z, d = [], []
    with open(fn) as fh:
        for line in fh:
            if line.startswith('#'): continue
            p = line.split()
            if len(p)>=2: z.append(float(p[0])); d.append(float(p[1])*1e-5)
    return np.array(z), np.array(d)

def load_rnemd(fn):
    z, d = [], []
    with open(fn) as fh:
        for line in fh:
            if line.startswith('#'): continue
            p = line.split()
            if len(p)>=5 and p[3]!='nan':
                z.append(float(p[0])); d.append(float(p[3])*10)
    return np.array(z), np.array(d)

def peff_calc(z_p, f_p, z_d, d_d):
    zmin = max(z_p.min(), z_d.min())
    zmax = min(z_p.max(), z_d.max())
    zg = np.linspace(zmin, zmax, int((zmax-zmin)/0.01)+1)
    fg = interp1d(z_p, f_p, fill_value='extrapolate')(zg)
    dg = interp1d(z_d, d_d, fill_value='extrapolate')(zg)
    dg = np.maximum(dg, dg[dg>0].min()*0.1)
    intg = np.exp(beta * fg) / dg
    R = np.trapz(intg, zg * NM_TO_CM)
    return 1.0/R, R

pmfs = {}
for i in [1,2,3]:
    pmfs['rep%d'%i] = load_pmf('pmf_replica%d_full.xvg'%i)
z_all = pmfs['rep1'][0]
f_avg = np.mean([pmfs[k][1] for k in pmfs], axis=0)
pmfs['combined'] = (z_all, f_avg)

z_hum, d_hum = load_hum('diffusion_profile.dat')
z_rne, d_rne = load_rnemd('RNEMD/diffusion_profile_rnemd.dat')

with open('peff_summary.txt', 'w', encoding='ascii') as out:
    out.write('P_eff SUMMARY TABLE\n')
    out.write('='*60 + '\n')
    out.write('beta = %.4f mol/kJ, RT = %.4f kJ/mol\n\n' % (beta, RT))
    out.write('%-10s %-12s %15s %8s\n' % ('D_source', 'PMF', 'P_eff(cm/s)', 'log10'))
    out.write('%-10s %-12s %15s %8s\n' % ('-'*10, '-'*12, '-'*15, '-'*8))
    
    for dname, zd, dd in [('Hummer', z_hum, d_hum), ('RNEMD_x10', z_rne, d_rne)]:
        for pname in ['rep1','rep2','rep3','combined']:
            zp, fp = pmfs[pname]
            P, R = peff_calc(zp, fp, zd, dd)
            out.write('%-10s %-12s %15.4e %8.2f\n' % (dname, pname, P, np.log10(P)))
    
    out.write('\n\nD_WATER COMPARISON\n')
    out.write('-'*40 + '\n')
    out.write('Hummer D_water(z>4)  = %.4e cm2/s\n' % np.mean(d_hum[z_hum>4]))
    out.write('RNEMD D_water(z>4)   = %.4e cm2/s (10x corrected)\n' % np.mean(d_rne[z_rne>4]))
    out.write('\n')
    out.write('Expected D_CNFD_water (Stokes-Einstein):\n')
    out.write('  r ~ 0.4 nm, eta = 8.9e-4 Pa.s (water 310K)\n')
    kBT = 1.38e-23 * 310
    r = 0.4e-9
    eta = 8.9e-4
    D_SE = kBT / (6 * 3.14159 * eta * r)
    out.write('  D_SE = %.4e m2/s = %.4e cm2/s\n' % (D_SE, D_SE*1e4))
    out.write('\n')
    out.write('INTERPRETATION:\n')
    if np.mean(d_hum[z_hum>4]) > 1e-6:
        out.write('  Hummer D_water = %.2e -- REASONABLE for CNFD in TIP3P\n' % np.mean(d_hum[z_hum>4]))
    out.write('  RNEMD D_water = %.2e -- ' % np.mean(d_rne[z_rne>4]))
    if np.mean(d_rne[z_rne>4]) < 1e-7:
        out.write('VERY LOW, suggests RNEMD method issues\n')
    elif np.mean(d_rne[z_rne>4]) < 1e-6:
        out.write('LOW, may reflect pulling artifact\n')
    else:
        out.write('REASONABLE\n')

print('Done. Results in peff_summary.txt')
