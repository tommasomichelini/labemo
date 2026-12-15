#bozza inziale

def current_fit(x, m, q):
    return m*x + q


def plot_iv(V, I, m, q, tag=""):

    uI = (1350e-6*np.abs(I) + 180e-6*2) / np.sqrt(3)  # DMM, 2A range
    
    x = np.linspace(V.min(), V.max(), 100)
    I_fit = current_fit(x, m, q)   
    res = (I - current_fit(V, m, q))
    lim = 1.15 * np.abs(res).max() * 1e6
    #pulls = res / (uI*1e3)  

    
    fig, (ax_top, ax_bottom) = plt.subplots(2, 1, figsize=(7,5), sharex=True,
    gridspec_kw={"height_ratios": [2.5, 1], "hspace": 0.1})
    ax_top.errorbar(V, I*1e3, yerr=uI*1e3, fmt="o", color="navy", label="Dati")
    ax_top.plot(x, I_fit*1e3, color="tab:red", label="Fit Lineare")
    ax_top.legend(frameon=False, loc="upper left")
    ax_top.set_ylabel("Corrente [mA]")
    ax_top.grid(linestyle="-", alpha=0.4, linewidth=0.6, zorder=0)

    ax_bottom.axhline(0, color="black", lw=1)
    #ax_bottom.axhline(0.2, color="gray", ls="--", lw=1)
    #ax_bottom.axhline(-0.2, color="gray", ls="--", lw=1)
    ax_bottom.scatter(V, res*1e6, color="navy", s=20) # in µA
    ax_bottom.set(xlabel="Tensione [V]", ylabel="Residui [µA]", ylim=(-lim, lim))
    ax_bottom.grid(linestyle="-", alpha=0.4, linewidth=0.6, zorder=0)

    
    plt.savefig(f"fit_{tag}.png", dpi=300, bbox_inches="tight")
    plt.show()


plot_iv(V1, I1, m1, q1, tag="R1")
plot_iv(V2, I2, m2, q2, tag="R2")
plot_iv(V3, I3, m3, q3, tag="R3")



# versione 2 + piccola

def current_fit(x, m, q):
    return m*x + q


def plot_iv(V, I, m, q, tag="", barre=True):

    uI = (1350e-6*np.abs(I) + 180e-6*2) / np.sqrt(3)  # DMM, 2A range
    
    x = np.linspace(V.min(), V.max(), 100)
    I_fit = current_fit(x, m, q)   
    res = (I - current_fit(V, m, q))
    lim = 1.15 * np.abs(res).max() * 1e6
    #pulls = res / (uI*1e3)  

    
    fig, (ax_top, ax_bottom) = plt.subplots(2, 1, figsize=(4,3.4), sharex=True,
    gridspec_kw={"height_ratios": [2.5, 1], "hspace": 0.15})
    ax_top.errorbar(V, I*1e3, yerr=(uI*1e3 if barre else None), fmt="o", ms=2.5, elinewidth=0.7, color="navy", label="Dati")
    ax_top.plot(x, I_fit*1e3, color="tab:red", lw=1, label="Fit Lineare")
    ax_top.legend(frameon=False, loc="upper left", fontsize=8)
    ax_top.set_ylabel("Corrente (mA)")
    ax_top.grid(linestyle="-", alpha=0.4, linewidth=0.5, zorder=0)

    ax_bottom.axhline(0, color="black", lw=0.8)
    #ax_bottom.axhline(0.2, color="gray", ls="--", lw=1)
    #ax_bottom.axhline(-0.2, color="gray", ls="--", lw=1)
    ax_bottom.scatter(V, res*1e6, color="navy", s=6) # in µA
    ax_bottom.set(xlabel="Tensione (V)", ylabel="Residui (µA)", ylim=(-lim, lim))
    ax_bottom.grid(linestyle="-", alpha=0.4, linewidth=0.5, zorder=0)

    
    plt.savefig(f"fit_{tag}.png", dpi=300, bbox_inches="tight")
    plt.show()

plot_iv(V1, I1, m1, q1, tag="R1", barre=False)
plot_iv(V2, I2, m2, q2, tag="R2")
plot_iv(V3, I3, m3, q3, tag="R3")