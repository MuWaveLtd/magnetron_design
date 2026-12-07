# Carter Chapter 15 — equation transcriptions

**Source:** R. G. Carter, *Microwave and RF Vacuum Electronic Power Sources* (Cambridge UP, 2018), Chapter 15 "Magnetrons".
**Method:** each equation was transcribed from its page crop (`../../evidence/crops/eq-carter-15.<n>.png`), not from the PDF text layer.
Page convention: printed page = PDF page − 35.
**Status:** `transcribed` = LaTeX read from the crop. Entries move to `verified` only after a symbol-by-symbol re-check (see the status table at the end).
Symbols are as in the book: `m_0` electron rest mass, `e` electron charge magnitude, `r_c` cathode radius, `r_a` anode radius (vane tips), `r_b` hub radius,
`B_z` axial flux density, `ω_s` angular velocity of the synchronous wave, `n` number of RF wavelengths around the anode (π-mode: n = N_v/2), `N_v` number of vanes.

## §15.2.1 Hub model (printed p. 569, PDF 604)

### eq-carter-15.1 — DC potential inside the hub (from 8.68)
$$V(r)=\frac{e}{8m_0}B_z^2 r^2\left(1-\frac{r_c^2}{r^2}\right)^2$$

### eq-carter-15.2 — DC potential outside the hub (from 8.72)
$$V(r)=\frac{e}{4m_0}B_z^2 r_b^2\left(1-\frac{r_c^4}{r_b^4}\right)\ln\!\left(\frac{r}{r_b}\right)+\frac{e}{8m_0}B_z^2 r_b^2\left(1-\frac{r_c^2}{r_b^2}\right)^2$$
Solved numerically for `r_b` with `V = V_a` at `r = r_a`.

### eq-carter-15.3 — radial DC field outside the hub
$$E_0=-\frac{e}{4m_0}B_z^2 r_b^2\left(1-\frac{r_c^4}{r_b^4}\right)\frac{1}{r}$$

### eq-carter-15.4 — angular velocity of an electron on the hub surface
$$\omega_b=\frac{\sqrt{2(e/m_0)V_b}}{r_b}$$

## §15.2.2 Interaction field (printed pp. 570–573, PDF 605–608)

### eq-carter-15.5 — tangential field of the m-th space harmonic at the anode surface (planar, from 4.37)
$$E_{xm}(x,h)=E_g\,\frac{w}{p}\left(\frac{\sin(\beta_m w/2)}{\beta_m w/2}\right)\exp j(\omega t-\beta_m x)$$
`E_g` uniform field between vane tips, `w` gap width, `p` pitch, `β_m = β_0 + 2πm/p`.

### eq-carter-15.6 — potential of the m-th space harmonic (quasi-static)
$$V_m(x,h)=-\int E_{xm}(x,h)\,dx=-j\,\frac{wE_g}{\beta_m p}\left(\frac{\sin(\beta_m w/2)}{\beta_m w/2}\right)\exp j(\omega t-\beta_m x)$$

### eq-carter-15.7 — space-harmonic amplitudes of the surface potential
$$V_{sm}=\frac{w}{\beta_m p}\left(\frac{\sin(\beta_m w/2)}{\beta_m w/2}\right)E_g$$

### eq-carter-15.8 — π-mode forward/backward surface potential (β_0 p = π)
$$V_{\pm}(x,h)=-j\,\frac{V_g}{\pi}\left(\frac{\sin(\pi w/2p)}{\pi w/2p}\right)\exp j(\omega t\mp\pi x/p)$$

### eq-carter-15.9 — amplitude of the standing potential wave
$$V_s=\frac{2}{\pi}\left(\frac{\sin(\pi w/2p)}{\pi w/2p}\right)V_g$$
`V_g` RF voltage between adjacent vane tips.

### eq-carter-15.10 — planar π-mode potential (Laplace solution)
$$V(x,y)=V_s\,\frac{\sinh(\pi y/p)}{\sinh(\pi h/p)}\cos(\pi x/p)$$
`h` cathode–anode spacing, `y` measured from the cathode.

### eq-carter-15.11 — planar tangential field
$$E_x(x,y)=V_s\,\frac{\pi}{p}\cdot\frac{\sinh(\pi y/p)}{\sinh(\pi h/p)}\sin(\pi x/p)$$

### eq-carter-15.12 — planar normal field
$$E_y(x,y)=-V_s\,\frac{\pi}{p}\cdot\frac{\cosh(\pi y/p)}{\sinh(\pi h/p)}\cos(\pi x/p)$$

### eq-carter-15.13 — Laplace's equation, cylindrical
$$\frac{1}{r}\frac{\partial}{\partial r}\!\left(r\frac{\partial V}{\partial r}\right)+\frac{1}{r^2}\frac{\partial^2 V}{\partial\theta^2}=0$$

### eq-carter-15.14 — separated form, n wavelengths round the anode
$$V(r,\theta)=V_r(r)\cos(n\theta)$$

### eq-carter-15.15 — radial equation
$$\frac{1}{r}\frac{\partial}{\partial r}\!\left(r\frac{\partial V_r}{\partial r}\right)-\frac{n^2}{r^2}V_r=0$$

### eq-carter-15.16 — general radial solution
$$V_r=A\,r^{n}+B\,r^{-n}$$

### eq-carter-15.17 — potential with V = 0 at r_c and V_s cos(nθ) at r_a
$$V(r,\theta)=V_s\left(\frac{R^{n}-R^{-n}}{R_a^{n}-R_a^{-n}}\right)\cos(n\theta),\qquad R=r/r_c,\;R_a=r_a/r_c$$

### eq-carter-15.18 — radial RF field
$$E_r=-\frac{\partial V}{\partial r}=-\frac{nV_s}{Rr_c}\left(\frac{R^{n}+R^{-n}}{R_a^{n}-R_a^{-n}}\right)\cos(n\theta)$$

### eq-carter-15.19 — tangential RF field
$$E_\theta=-\frac{1}{r}\frac{\partial V}{\partial\theta}=\frac{nV_s}{Rr_c}\left(\frac{R^{n}-R^{-n}}{R_a^{n}-R_a^{-n}}\right)\sin(n\theta)$$

### eq-carter-15.20 — travelling-wave amplitude vs gap voltage (circular, π-mode)
$$V_1=\frac{1}{\pi}\left(\frac{\sin(wN_v/4r_a)}{wN_v/4r_a}\right)V_g$$
`p = 2π r_a/N_v`, gap between vane tips `w = p − t`.

## §15.2.3 Threshold condition (printed pp. 573–579, PDF 608–614)

### eq-carter-15.21 — synchronous angular velocity
$$\frac{d\theta}{dt}=\pm\frac{\omega}{n}=\pm\omega_s$$

### eq-carter-15.22 — characteristic voltage V_0 (also the V_T at which π-mode oscillation can begin)
$$V_0=\frac{m_0}{2e}\,r_a^2\,\omega_s^2$$

### eq-carter-15.23 — characteristic field B_0
$$B_0=\frac{2m_0\omega_s}{e}\cdot\frac{1}{\left(1-r_c^2/r_a^2\right)}$$

### eq-carter-15.24 — (B_0, V_0) lies on the Hull cut-off curve (8.59)
$$V_0=\frac{e}{8m_0}B_0^2 r_a^2\left(1-\frac{r_c^2}{r_a^2}\right)^2$$

### eq-carter-15.25 — Hull cut-off curve, normalised
$$\frac{V_b}{V_0}=\frac{B_z^2}{B_0^2}$$

### eq-carter-15.26 — radial equation of motion (polar coordinates)
$$m_0\left[\frac{d^2r}{dt^2}-r\left(\frac{d\theta}{dt}\right)^2\right]=F_r$$

### eq-carter-15.27 — angular momentum equation
$$\frac{d}{dt}\left(m_0r^2\frac{d\theta}{dt}\right)=rF_\theta$$

### eq-carter-15.28 — energy equation
$$\frac{d}{dt}\left\{\frac{m_0}{2}\left[\left(\frac{dr}{dt}\right)^2+r^2\left(\frac{d\theta}{dt}\right)^2\right]\right\}=F_r\frac{dr}{dt}+F_\theta r\frac{d\theta}{dt}$$

### eq-carter-15.29 — rotating (synchronous) frame
$$\theta'=\theta-\omega_s t$$

### eq-carter-15.30 — radial equation in the rotating frame
$$m_0\left[\frac{d^2r}{dt^2}-r\left(\frac{d\theta'}{dt}\right)^2-2r\omega_s\frac{d\theta'}{dt}-r\omega_s^2\right]=F_r$$

### eq-carter-15.31 — angular equation in the rotating frame
$$\frac{d}{dt}\left(m_0r^2\frac{d\theta'}{dt}+m_0r^2\omega_s\right)=rF_\theta$$

### eq-carter-15.32 — energy equation in the rotating frame
$$\frac{d}{dt}\left\{\frac{m_0}{2}\left[\left(\frac{dr}{dt}\right)^2+r^2\left(\frac{d\theta'}{dt}\right)^2\right]\right\}=F_r\frac{dr}{dt}+F_\theta r\frac{d\theta'}{dt}+\frac{d}{dt}\left(\frac12 m_0\omega_s^2r^2\right)$$

### eq-carter-15.33 — radial force
$$F_r=-e\left(E_r+r\frac{d\theta}{dt}B_z\right)=-e\left(E_r+r\frac{d\theta'}{dt}B_z+r\omega_sB_z\right)$$

### eq-carter-15.34 — tangential force
$$F_\theta=-e\left(E_\theta-\frac{dr}{dt}B_z\right)$$

### eq-carter-15.35 — energy equation with forces substituted
$$-\frac{d}{dt}\left\{\frac{m_0}{2e}\left[\left(\frac{dr}{dt}\right)^2+r^2\left(\frac{d\theta'}{dt}\right)^2\right]\right\}=E_r\frac{dr}{dt}+r\omega_sB_z\frac{dr}{dt}+E_\theta r\frac{d\theta'}{dt}-\frac{d}{dt}\left(\frac{m_0}{2e}\omega_s^2r^2\right)$$

### eq-carter-15.36 — integral from cathode (1) to anode (2)
$$-\left\{\frac{m_0}{2e}\left[\left(\frac{dr}{dt}\right)^2+r^2\left(\frac{d\theta'}{dt}\right)^2\right]\right\}_1^2=\int_{r_c}^{r_a}E_r\,dr+\omega_sB_z\int_{r_c}^{r_a}r\,dr+\int_{\theta_c'}^{\theta_a'}rE_\theta\,d\theta'-\left(\frac{m_0}{2e}\omega_s^2r^2\right)_1^2$$

### eq-carter-15.37 — threshold voltage, finite RF field
$$V_T=\frac12\omega_sB_z\left(r_a^2-r_c^2\right)-\frac{m_0}{2e}\omega_s^2r_a^2+\int_{\theta_c'}^{\theta_a'}rE_\theta\,d\theta'$$

### eq-carter-15.38 — definition of V_T
$$V_T=-\int_{r_c}^{r_a}E_r\,dr$$

### eq-carter-15.39 — threshold (Hartree) voltage, vanishing RF field
$$V_T=\frac12\omega_sB_z\left(r_a^2-r_c^2\right)-\frac{m_0}{2e}\omega_s^2r_a^2$$

### eq-carter-15.40 — threshold line: tangent to the Hull curve at (B_0, V_0)
$$\frac{V_T}{V_0}=\frac{2B_z}{B_0}-1$$

## §15.2.3 (continued) Hub–anode synchronism (printed pp. 578–579, PDF 613–614)
Alternative threshold derivation: synchronism between the slow space-charge wave on the hub and the anode wave (planar, then circular).
`u_0` unperturbed drift velocity, `ω_c = eB_z/m_0` cyclotron frequency, `ω_p` plasma frequency on the hub surface (8.67), `d` hub-to-anode spacing.

### eq-carter-15.41 — propagation constants of space-charge waves, planar magnetron
$$u_0\beta_{\pm}=\omega-\frac{\omega_c}{2}\mp\left[\left(\frac{\omega_c}{2}\right)^2+\frac{\omega_p^2}{1+\coth\beta d}\right]^{1/2}$$

### eq-carter-15.42 — same, with the hub-surface plasma frequency substituted (circular)
$$u_0\beta_{\pm}=\omega-\frac{\omega_c}{2}\mp\frac{\omega_c}{2}\left[1+\frac{2\left(1+r_c^4/r_b^4\right)}{1+\coth\!\big(\beta(r_a-r_b)\big)}\right]^{1/2}$$

### eq-carter-15.43 — synchronous condition
$$\beta_-=\frac{n}{r_b}$$

### eq-carter-15.44 — threshold voltage is the root of
$$\omega-n\omega_b-\frac{\omega_c}{2}+\frac{\omega_c}{2}\left[1+\frac{2\left(1+r_c^4/r_b^4\right)}{1+\coth\!\big(n(r_a/r_b-1)\big)}\right]^{1/2}=0$$
`ω_b` from (15.4); `r_b` from the numerical solution of (15.2).

## §15.2.4 Electronic efficiency (printed p. 580, PDF 615)

### eq-carter-15.45 — power balance
$$P_{rf}=P_{dc}-P_a-P_c$$
`P_a`, `P_c` thermal power dissipated on the anode and cathode.

### eq-carter-15.46 — electronic efficiency
$$\eta_e=1-\frac{P_a+P_c}{P_{dc}}$$

### eq-carter-15.47 — assuming radial impact energy ≈ tangential energy (eV_0), and P_c neglected
$$\eta_e\approx 1-\frac{2V_0}{V_a}$$

### eq-carter-15.48 — operating near threshold (V_a ≈ V_T)
$$\eta_e\approx 1-\frac{2V_0}{V_T}$$

### eq-carter-15.49 — efficiency vs magnetic field
$$\eta_e\approx\frac{2B_z-3B_0}{2B_z-B_0}$$

## §15.3 Magnetron anodes — equivalent circuit (printed pp. 581–582, PDF 616–617)
Vane-type anode as a ring of coupled resonators. `L_1, C_1` cavity inductance/capacitance, `C_0` vane-tip-to-cathode capacitance, `φ` phase shift per cavity,
`ω_1 = 1/√(L_1C_1)` cavity resonant frequency.

### eq-carter-15.50 — admittance of a cavity at the vane tips
$$Y_a(\omega)=j\left(\omega C_1-\frac{1}{\omega L_1}\right)=j\omega C_1\left(1-\frac{\omega_1^2}{\omega^2}\right)$$

### eq-carter-15.51 — admittance of the cathode–anode space
$$Y_k(\omega,\phi)=\frac{j\omega C_0}{2\left(1-\cos\phi\right)}$$

### eq-carter-15.52 — resonance condition
$$Y_a(\omega)+Y_k(\omega,\phi)=0$$

### eq-carter-15.53 — dispersion relation (low-pass characteristic)
$$\cos\phi=1-\frac{C_0}{2C_1}\cdot\frac{1}{\left(\omega_1^2/\omega^2-1\right)}$$

### eq-carter-15.54 — π-mode angular frequency (φ = π)
$$\omega=\frac{\omega_1}{\sqrt{1+C_0/4C_1}}=\omega_\pi$$

### eq-carter-15.55 — allowed phase shifts (integral number of wavelengths round the anode)
$$\phi_n=\frac{2n\pi}{N_v};\qquad n=0,1,\ldots,N_v/2$$

### eq-carter-15.56 — dispersion relation rearranged for ω/ω_1
$$\frac{\omega}{\omega_1}=\left(1+\frac{C_0}{2C_1}\cdot\frac{1}{1-\cos\phi}\right)^{-1/2}$$

## §15.3 Cavity capacitance and resonance of vane cavities (printed pp. 584–586, PDF 619–621)
Wedge-shaped cavity with open ends. `k = ω/c`, `L_a` anode axial length, `ψ = 2π/N_v` angular pitch, `t` vane thickness, `r_1`, `r_2` radii measured from the point where the
vane projections intersect (Fig. 15.13(b)).

### eq-carter-15.57 — input admittance of a wedge-shaped cavity with open ends
$$Y=j\sqrt{\frac{\varepsilon_0}{\mu_0}}\cdot\frac{L_a}{\psi r_a}\cdot\left\{\frac{J_0(kr_1)Y_1(kr_2)-J_1(kr_2)Y_0(kr_1)}{J_1(kr_1)Y_1(kr_2)-J_1(kr_2)Y_1(kr_1)}\right\}$$

### eq-carter-15.58 — inner radius of the wedge
$$r_1=r_a-\frac{t}{\psi}$$

### eq-carter-15.59 — resonance condition (Y = 0 at k = k_0 = ω_0/c)
$$J_0(k_0r_1)Y_1(k_0r_2)-J_1(k_0r_2)Y_0(k_0r_1)=0$$

### eq-carter-15.60 — equivalent-circuit admittance of the resonator
$$Y=j\omega C_r\left[1-\left(\frac{\omega_0}{\omega}\right)^2\right]$$

### eq-carter-15.61 — derivative of (15.60) with respect to ω
$$\frac{dY}{d\omega}=jC_r\left[1+\left(\frac{\omega_0}{\omega}\right)^2\right]$$

### eq-carter-15.62 — resonator capacitance from the slope of (15.57)
$$C_r=-\frac{j}{2c}\left(\frac{dY}{dk}\right)_{k=k_0}$$

### eq-carter-15.63 — fringing capacitance at the vane tips
$$C_f=\frac{\varepsilon_0L_a}{\pi}\left\{1+\ln\!\left(\frac{4}{\pi\mu}\right)\right\}$$

### eq-carter-15.64 — slot-to-pitch ratio
$$\mu=\frac{N_vw}{2\pi r_a}$$

### eq-carter-15.65 — cavity capacitance including fringing
$$C_1=C_r+C_f$$

### eq-carter-15.66 — upper bound on vane-to-cathode capacitance C_0 (concentric equipotentials)
$$C_U=\frac{\varepsilon_0L_a}{\ln(r_a/r_c)}\cdot\frac{2\pi}{N_v}$$

### eq-carter-15.67 — lower bound (field confined to wedges ending on vane tips)
$$C_L=\frac{\varepsilon_0L_a}{\ln(r_a/r_c)}\cdot\frac{t}{r_a}$$

### eq-carter-15.68 — C_0 as the geometric mean of the bounds
$$C_0=\sqrt{C_LC_U}$$
Assumes the cathode is a cylinder.

## §15.3.1 Strapped anodes (printed pp. 587–590, PDF 622–625)
Straps modelled as TEM lines joining alternate vanes. `V_0` here is the vane-tip voltage amplitude (not the characteristic voltage), `q` vane index, `Y_c` characteristic admittance of the strap line,
`k = ω/c`, `p` vane pitch, `V_±` forward/backward wave amplitudes on strap 1.

### eq-carter-15.69 — vane-tip voltages
$$V=V_0\exp(jq\phi)$$

### eq-carter-15.70 — voltage on strap 1 for 0 ≤ x ≤ 2p
$$V_1=V_+\exp(-jkx)+V_-\exp(jkx)$$

### eq-carter-15.71 — at x = 0
$$V_1=V_0=V_++V_-$$

### eq-carter-15.72 — at x = 2p
$$V_1=V_0\exp(2j\phi)=V_+\exp(-2jkp)+V_-\exp(2jkp)$$

### eq-carter-15.73 — eliminating V_−
$$V_0\left[\exp(2j\phi)-\exp(2jkp)\right]=-2jV_+\sin(2kp)$$

### eq-carter-15.74 — eliminating V_+
$$V_0\left[\exp(2j\phi)-\exp(-2jkp)\right]=2jV_-\sin(2kp)$$

### eq-carter-15.75 — current in +x direction just beyond x = 0
$$I_+=Y_c\left(V_+-V_-\right)$$

### eq-carter-15.76 — I_+ after substitution
$$I_+=\frac{jY_cV_0}{\sin(2kp)}\Big(\exp(2j\phi)-\cos(2kp)\Big)$$

### eq-carter-15.77 — current in −x direction just before x = 0
$$I_-=\frac{jY_cV_0}{\sin(2kp)}\Big(\exp(-2j\phi)-\cos(2kp)\Big)$$

### eq-carter-15.78 — total current from vane to strap
$$I=jY_cV_0\left(\frac{2\cos(2\phi)-2\cos(2kp)}{\sin(2kp)}\right)$$

### eq-carter-15.79 — in terms of the cavity loop current i
$$I=i\left(1-\exp(-j\phi)\right)$$

### eq-carter-15.80 — voltage driving the loop current
$$V=V_0\left(1-\exp(j\phi)\right)$$

### eq-carter-15.81 — admittance presented to the cavity by the straps
$$Y_s(\omega,\phi)=\frac{i}{V}=jY_c\left(\frac{\cos(2\phi)-\cos(2kp)}{\sin(2kp)\left(1-\cos(\phi)\right)}\right)$$
Carter notes this differs from Yu and Hess [26] but believes it correct.

### eq-carter-15.82 — dispersion of the strapped anode
$$Y_a(\omega)+Y_k(\omega,\phi)+Y_s(\omega,\phi)=0$$
`Y_c` is unknown and is used as an adjustable fitting parameter.

## §15.3.2 Rising-sun anodes (printed pp. 590–591, PDF 625–626)
Alternating cavities with `(L_1, C_1)` and `(L_2, C_2)` coupled through `C_0`.

### eq-carter-15.83 — dispersion determinant
$$\begin{vmatrix} Z_1+2Z_0 & -Z_0\left(1+\exp(2j\phi)\right)\\ -Z_0\left(1+\exp(-2j\phi)\right) & Z_2+2Z_0\end{vmatrix}=0$$

### eq-carter-15.84 — impedance of cavity type 1
$$Z_1=\left(j\omega C_1+1/j\omega L_1\right)^{-1}$$

### eq-carter-15.85 — impedance of cavity type 2
$$Z_2=\left(j\omega C_2+1/j\omega L_2\right)^{-1}$$

### eq-carter-15.86 — impedance of the cathode–anode coupling
$$Z_0=1/j\omega C_0$$

### eq-carter-15.87 — expanded dispersion relation
$$\cos^2\phi=\left(1+\frac{Z_1}{2Z_0}\right)\left(1+\frac{Z_2}{2Z_0}\right)=\cos\phi_1\cos\phi_2$$

## §15.4 Magnetron properties (printed pp. 597–599, PDF 632–634)

### eq-carter-15.88 — frequency depression by electron loading (frequency pushing)
$$\frac{\Delta f}{f_0}\sim\frac{0.6}{Q_L}$$
`f_0` unloaded resonant frequency of the anode, `Q_L` loaded Q (Fig. 15.28).

### eq-carter-15.89 — admittance of the unloaded resonator
$$Y_U=G_U\left[1+jQ_U\left(\frac{\omega}{\omega_0}-\frac{\omega_0}{\omega}\right)\right]$$

### eq-carter-15.90 — external admittance for a mismatched load (VSWR S, electrical length θ)
$$Y_E=\frac{S+j\tan\theta}{1+jS\tan\theta}\,G_E$$

### eq-carter-15.91 — resonance with S = 1.5 at the θ giving the largest imaginary part (|Im Y_E| = 0.417 G_E)
$$Q_UG_U\left(\frac{\omega}{\omega_0}-\frac{\omega_0}{\omega}\right)\pm0.417\,G_E=0$$

### eq-carter-15.92 — frequency shift
$$\frac{2\Delta\omega}{\omega_0}=\pm\frac{0.417}{Q_E}$$

### eq-carter-15.93 — frequency pulling figure (S = 1.5)
$$f_p=0.417\,\frac{f_0}{Q_E}$$

## §15.6 Simple models — rigid-spoke model with a zero- or first-order hub (printed pp. 606–609, PDF 641–644)
`I_c` total cathode emission current, `α` fraction of it returning to the cathode, `δ` secondary-emission coefficient, `ρ_b` space-charge density at the hub surface,
`L_a` anode length, `n` mode number, `θ'` azimuth in the frame rotating with the wave, `V_1` amplitude of the synchronous RF wave (15.20), `I_CL` Child–Langmuir current (5.70).

### eq-carter-15.94 — anode current
$$I_a=(1-\alpha)I_c$$

### eq-carter-15.95 — available secondary-emission current
$$I_s=\alpha\,\delta\,I_c$$

### eq-carter-15.96 — space-charge density at the hub surface (from 8.67)
$$\rho_b=\frac{\varepsilon_0m_0}{2e}\,\omega_c^2\left(1+\frac{r_c^4}{r_b^4}\right),\qquad \omega_c=\frac{eB_z}{m_0}$$

### eq-carter-15.97 — radial drift at the base of a spoke (from 15.34)
$$\frac{dr}{dt}\approx\frac{E_\theta}{B_z}$$

### eq-carter-15.98 — anode current from the conducting angle range
$$I_a=n\rho_br_bL_a\int_{\theta_1'}^{\theta_2'}\frac{E_\theta}{B_z}\,d\theta'$$

### eq-carter-15.99 — cathode current at cut-off (≈ 0.7 of Child–Langmuir)
$$(1-\alpha)I_c+2\alpha I_c\approx0.7\,I_{CL}$$

### eq-carter-15.100 — fraction of electrons returned to the cathode (n spokes)
$$\alpha=1-\frac{n\left(\theta_2'-\theta_1'\right)}{2\pi}$$

### eq-carter-15.101 — cathode current
$$I_c\approx\frac{0.7}{1+\alpha}\,I_{CL}$$

### eq-carter-15.102 — anode current (first-order hub)
$$I_a=\left(\frac{1-\alpha}{1+\alpha}\right)0.7\,I_{CL}$$

### eq-carter-15.103 — back-bombardment current on the cathode
$$I_b=\left(\frac{\alpha}{1-\alpha}\right)I_a$$

### eq-carter-15.104 — condition for an electron to reach the anode (rotating frame)
$$V_a+V_1\cos n\theta'\geq V_T$$

### eq-carter-15.105 — limiting angle of the conducting range (θ_1' = 0)
$$\theta_2'=\frac{1}{n}\cos^{-1}\!\left(\frac{V_T-V_a}{V_1}\right)$$

### eq-carter-15.106 — fraction of electrons returned to the cathode
$$\alpha=1-\frac{1}{2\pi}\cos^{-1}\!\left(\frac{V_T-V_a}{V_1}\right)$$

### eq-carter-15.107 — anode current, zero-order hub (from 15.19 and 15.98); `R_b = r_b/r_c`, `R_a = r_a/r_c`
$$I_a=\frac{n^2\rho_bL_aV_1}{B_z}\left(\frac{R_b^{n}-R_b^{-n}}{R_a^{n}-R_a^{-n}}\right)\int_0^{\theta_c'}\sin(n\theta')\,d\theta'$$
Source form kept: upper limit is printed `θ_c'`; (15.105) and (15.108) use `θ_2'`. Likely the same quantity (see discrepancies).

### eq-carter-15.108 — integral evaluated
$$I_a=\frac{n\rho_bL_aV_1}{B_z}\left(\frac{R_b^{n}-R_b^{-n}}{R_a^{n}-R_a^{-n}}\right)\left(1-\cos n\theta_2'\right)$$

## §15.6.3 Guiding-centre orbits (printed pp. 609–612, PDF 644–647)
Slow-drift approximation (radial acceleration and angular acceleration neglected). `ω_c = eB_z/m_0`.

### eq-carter-15.109 — radial equation of motion (rotating frame, small radial acceleration)
$$\left\{\omega_c-2\omega_s-\frac{d\theta'}{dt}\right\}r\frac{d\theta'}{dt}=-\frac{e}{m_0}E_r-\left\{\omega_c-\omega_s\right\}r\omega_s$$

### eq-carter-15.110 — tangential equation of motion
$$\left\{\omega_c-2\omega_s-2\frac{d\theta'}{dt}\right\}\frac{dr}{dt}=\frac{e}{m_0}E_\theta$$

### eq-carter-15.111 — guiding-centre angular velocity
$$\frac{d\theta'}{dt}=-\frac{E_r}{B_zr}-\omega_s$$
`E_r` is the sum of the DC (15.3) and RF (15.18) fields.

### eq-carter-15.112 — guiding-centre radial velocity
$$\frac{dr}{dt}=\frac{E_\theta}{B_z}$$

### eq-carter-15.113 — angular velocity from the potentials in the rotating frame
$$\frac{d\theta'}{dt}=\frac{1}{B_zr}\frac{\partial}{\partial r}\left(V-\frac{m_0}{2e}\omega_s\omega_cr^2\right)$$

### eq-carter-15.114 — radial velocity from the potential
$$\frac{dr}{dt}=-\frac{1}{B_zr}\cdot\frac{\partial V}{\partial\theta'}$$

### eq-carter-15.115 — total potential U
$$U=V-\frac{m_0}{2e}\omega_c\omega_s\left(r^2-r_c^2\right)$$
Zero on the cathode surface.

### eq-carter-15.116
$$\frac{d\theta'}{dt}=\frac{1}{B_zr}\cdot\frac{\partial U}{\partial r}$$

### eq-carter-15.117
$$\frac{dr}{dt}=-\frac{1}{B_zr}\cdot\frac{\partial U}{\partial\theta'}$$

### eq-carter-15.118 — on the cathode, where V = 0
$$\frac{d\theta'}{dt}=-\omega_s$$

### eq-carter-15.119 — U with DC and RF potentials from (15.1), (15.2), (15.17)
$$U(r,\theta')=V_0(r)+V_1(r)\cos(n\theta')-\frac{m_0}{2e}\omega_c\omega_s\left(r^2-r_c^2\right)$$

### eq-carter-15.120 — electron kinetic energy (in volts)
$$T(r,\theta')=\frac{m_0}{2e}\left(\dot r^2+r^2\dot\theta'^2\right)$$

### eq-carter-15.121 — Hamiltonian
$$H=T+V$$

### eq-carter-15.122 — trajectory of an electron starting on the hub at (r_b, θ_0')
$$H(r,\theta')=H(r_b,\theta_0')$$

### eq-carter-15.123 — guiding-centre trajectory (T ≈ 0.1 U neglected)
$$\cos(n\theta')=\frac{1}{V_1(r)}\left\{V_0(r_b)-V_0(r)+V_1(r_b)\cos(n\theta_0')+\frac{m_0}{2e}\omega_c\omega_s\left(r^2-r_b^2\right)\right\}$$

### eq-carter-15.124 — radius at which nθ' = π (limiting trajectory); d θ'/dt = 0 in (15.111)
$$\frac{e}{4m_0}\cdot\frac{B_zr_b^2}{r^2}\left(1-\frac{r_c^4}{r_b^4}\right)-\frac{nV_s}{B_zr^2}\left(\frac{r^{n}+r^{-n}}{r_a^{n}-r_a^{-n}}\right)-\omega_s=0$$
Source form kept (lower-case `r` in the bracket, as printed; (15.18) uses `R = r/r_c`).

## §15.6.4–15.6.5 Trajectory model and output power (printed pp. 612–614, PDF 647–649)

### eq-carter-15.125 — initial angular velocity on the hub surface (from 15.1, 15.4)
$$\frac{d\theta'}{dt}=\frac12\omega_c\left(1-\frac{r_c^2}{r_b^2}\right)-\omega_s$$

### eq-carter-15.126 — energy with which electrons strike the anode (volts)
$$V_{ia}=\frac{m_0}{2e}\left(\dot r^2+r_a\dot\theta^2\right)$$
Source form kept: `r_a` is printed to the first power inside the bracket. Dimensionally `r_a^2` would be expected (see discrepancies). No prime on `θ`: stationary-frame angular velocity.

### eq-carter-15.127 — empirical cathode dissipation (Vaughan [13])
$$P_c=\frac{0.04\,I_aV_a}{\cos(n\theta)}$$
Text: ≈ 5 % of input power at the normal operating point, up to 50 % at very low input when `nθ_s → π/2` (θ printed without subscript).

### eq-carter-15.128 — RF power delivered to the anode circuit
$$P_a=\frac12\left(G_U+G_E\right)V_g^2$$
`G_U`, `G_E` conductances of the anode (unloaded) and external load; `V_g` RF gap voltage. NB: here `P_a` is the RF power delivered to the anode circuit, not the anode dissipation of (15.45)/(15.155).

## §15.6.6 Rieke diagram (printed p. 616, PDF 651)
`ρ` voltage reflection coefficient of the load, `φ` its phase angle, `G_E0` matched external conductance.

### eq-carter-15.129 — external admittance as the load is varied
$$Y_E=G_{E0}\left(\frac{1+\rho\exp j\phi}{1-\rho\exp j\phi}\right)=G_E+jB_E$$

### eq-carter-15.130 — frequency shift
$$\Delta f=\frac{f_0}{2Q_E}B_E$$

### eq-carter-15.131 — RF current in the anode circuit
$$I_1=V_gG_L\left(1+jQ_L\left(\frac{\omega}{\omega_0}-\frac{\omega_0}{\omega}\right)\right)$$

## §15.6.7 Frequency pushing (printed pp. 617–619, PDF 652–654)
`φ` phase of the circuit current relative to the gap voltage, `φ_s` phase of the spoke relative to the tangential field, `φ_c` phase of the conduction current, `Δ` half-angle of spoke
(Fig. 15.36), `I_1r` fundamental of the conduction current, `I_gr`/`I_gθ` radial/tangential components of the RF current in the anode circuit.

### eq-carter-15.132 — phase angle of current relative to voltage
$$\tan\phi=Q_L\left(\frac{\omega}{\omega_0}-\frac{\omega_0}{\omega}\right)\approx Q_L\frac{2\Delta\omega}{\omega_0}$$

### eq-carter-15.133 — phase of the spoke relative to the tangential field
$$\phi_s=n\theta_s-\frac{\pi}{2}$$

### eq-carter-15.134 — phase of the conduction current
$$\phi_c=n\theta_s-\pi$$

### eq-carter-15.135 — fundamental harmonic of the conduction current
$$I_{1r}=2I_a\frac{\sin\Delta}{\Delta}$$

### eq-carter-15.136 — RF power transferred to the anode by the conduction current
$$P_r=\frac12I_{1r}V_1\cos\phi_c$$

### eq-carter-15.137 — same, in terms of the anode-circuit current
$$P_r=\frac12I_{gr}V_g\cos\phi_c$$

### eq-carter-15.138
$$I_{gr}=2I_a\frac{V_1}{V_g}$$
`V_1/V_g` from (15.20).

### eq-carter-15.139 — component of RF current in phase with the gap voltage
$$I_g\cos\phi=V_g\left(G_U+G_E\right)$$

### eq-carter-15.140 — phasor relation (Fig. 15.39)
$$V_g\left(G_U+G_E\right)=I_{g\theta}\cos\phi_s+I_{gr}\sin\phi_s$$

### eq-carter-15.141
$$I_{g\theta}=\frac{V_g\left(G_U+G_E\right)-I_{gr}\sin\phi_s}{\cos\phi_s}$$

### eq-carter-15.142 — frequency pushing via (15.132)
$$\tan\phi=\frac{I_{g\theta}\sin\phi_s-I_{gr}\cos\phi_s}{V_g\left(G_U+G_E\right)}$$

## §15.7 Magnetron design (printed pp. 620–623, PDF 655–658)

### eq-carter-15.143 — dimensionless anode voltage (Clogston [64]); `η = e/m_0` (inferred — not defined on these pages)
$$v=\frac{\eta V_a}{r_a^2\omega_s^2}$$

### eq-carter-15.144 — dimensionless magnetic field
$$b=\frac{\eta B_z}{\omega_s}=\frac{\omega_c}{\omega_s}$$

### eq-carter-15.145 — dimensionless anode current
$$i=\frac{\eta I_a}{\varepsilon_0r_a^3\omega_s^3}$$

### eq-carter-15.146 — anode radius vs number of vanes (from 15.22, ω_s = 2ω/N_v)
$$r_a=\frac{\sqrt{2(e/m_0)V_0}}{2\omega}\,N_v$$

### eq-carter-15.147 — field decay from the anode towards the hub (planar), from (15.11); valid for d/p > 2
$$\frac{E_x(x,d)}{E_x(x,h)}=\frac{\sinh(\pi d/p)}{\sinh(\pi h/p)}\approx\exp\!\big(\pi(d-h)/p\big)$$
`d` distance from the cathode to the hub surface, `h` cathode–anode spacing.

### eq-carter-15.148 — Slater ratio R
$$R=-\ln\left|\frac{E_x(x,d)}{E_x(x,h)}\right|=\frac{\pi(h-d)}{p}$$

### eq-carter-15.149 — planar Hull relation, hub depth (from 8.12 and 8.25)
$$\frac{V_a}{V_H}=\frac{d}{h}\left(2-\frac{d}{h}\right)$$

### eq-carter-15.150
$$\frac{d}{h}=1-\sqrt{1-\frac{V_a}{V_H}}$$

### eq-carter-15.151
$$R=\frac{\pi h}{p}\sqrt{1-\frac{V_a}{V_H}}$$

### eq-carter-15.152 — planar equivalent of the circular geometry
$$h=r_a-r_c$$

### eq-carter-15.153
$$p=\frac{\pi\left(r_a+r_c\right)}{N_v}$$
Mean circumference of the interaction space divided by `N_v`.

### eq-carter-15.154 — modified Slater factor R′ (≈ 2 for a wide range of designs)
$$R'=N_v\left(\frac{r_c-r_a}{r_c+r_a}\right)\sqrt{1-\frac{V_a}{V_H}}$$
Source form kept. With (15.151)–(15.153) one expects `(r_a − r_c)/(r_a + r_c)`; as printed R′ is negative for `r_c < r_a` (see discrepancies).

### eq-carter-15.155 — anode dissipation (cathode dissipation neglected)
$$P_a=P_{dc}-P_{rf}$$

### eq-carter-15.156 — vane-tip temperature
$$T_v=P_a\frac{L_{th}}{\kappa A_v}+T_r$$
`L_th` thermal path length to the cooling channel, `κ` thermal conductivity (copper: 401 W m⁻¹ K⁻¹), `A_v` total cross-section of the vanes normal to the heat flow, `T_r` temperature of the cooling channel.

---

## Verification status (read this before relying on any entry)

| Equations | Pages (printed / PDF) | Status | Basis |
|---|---|---|---|
| 15.57–15.156 | 584–623 / 619–658 | **verified (visual)** | Each LaTeX entry compared by eye with its page crop, symbol by symbol. |
| 15.1–15.56 | 569–582 / 604–617 | **transcribed only (visual check pending)** | Written from the PDF text layer plus the crops' known structure. The visual re-check could not be completed because the image-viewing budget ran out. Partly covered by the algebra checks below. |

Algebra / numerical consistency checks that passed (these test the transcription for internal consistency; they do not replace the visual check):

* (15.24) follows from (15.22) and (15.23); (15.40) follows from (15.39), (15.22), (15.23); (15.49) follows from (15.48) and (15.40).
* (15.1) and (15.2) are continuous at `r = r_b`; (15.3) equals `−dV/dr` of (15.2).
* (15.17) satisfies `V(r_c)=0`, `V(r_a)=V_s`; (15.18) equals `−∂V/∂r` of (15.17); (15.11) and (15.12) equal `−∇V` of (15.10).
* (15.56) satisfies the resonance condition (15.50)–(15.52); (15.54) and (15.53) agree with it.
* (15.83) expands to (15.87); (15.78) = (15.76)+(15.77); (15.79)–(15.81) give (15.81).
* (15.150) solves (15.149).

**Not yet checked:** the bespoke symbol definitions in a few entries (e.g. `u_0`, `ω_p`, `d` in 15.41–15.44; `Δ`, `φ_s` in 15.133–15.142) are taken from the surrounding text and not re-read against it.

## Discrepancies and ambiguities in the source (kept as printed above)

1. **(15.154)** is printed with `(r_c − r_a)/(r_c + r_a)`. With (15.151)–(15.153) one expects `(r_a − r_c)/(r_a + r_c)`; as printed R′ is negative for `r_c < r_a`. The case study only works with the positive form.
2. **(15.107)** has upper limit `θ′_c`; (15.105) and (15.108) use `θ′_2`. Probably the same quantity.
3. **(15.126)** prints `r_a` (first power) with `θ̇²`; dimensionally `r_a²` is expected. Confirmed from a zoomed crop that the printed form is `r_a`.
4. **(15.127)** uses `cos(nθ)` with no subscript; the text says `nθ_s → π/2` at very low input.
5. **(15.128)** uses `P_a` for RF power delivered to the anode circuit; (15.45)/(15.155) use `P_a` for anode dissipation.
6. **(15.143)–(15.145)** use `η`, which is not defined on these pages (inferred `e/m_0`). `ω` in (15.146) is not defined there either (inferred `2πf` of the π mode).
7. **(15.124)** mixes lower-case `r` (as printed) with the `R = r/r_c` notation of (15.18).
8. **(15.88)** prints `Δf/f_0 ~ 0.6/Q_L`, which the text gives as approximate (peak-depression estimate, Fig. 15.28).
9. **(15.45)** is stated for the cathode term "typically < 5 %", up to 50 % at low output (p. 580).

Cross-chapter equations referenced but **not** in this file (not extracted): (4.37) → used in (15.5); (5.70) Child–Langmuir → (15.99); (8.12), (8.25), (8.59), (8.67), (8.68), (8.72) → (15.1)–(15.3), (15.24), (15.96), (15.149); (19.x) and Chapter 18 for cathode emission.
