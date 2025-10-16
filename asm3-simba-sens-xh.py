import pandas as pd
import numpy as np
import os
from pathlib import Path

from cadet import Cadet

# from scipy.interpolate import interp1d
import matplotlib.pyplot as plt

# get data from SIMBA
simba_data = pd.read_excel("./ref_CSTR_ASM3hC_simulation_results.xlsx")

with_sens = True

# parameters for the simulation
ncomp = 13
# S0: 0, SS: 1, SNH: 2, SNO: 3, SN2: 4, SALK: 5, SI: 6, XI: 7, XS: 8, XH: 9, XSTO: 10, XA: 11, XMI: 12
init_c = [0.1, 6750, 16, 1350, 0, 5, 100, 25, 6750, 2500, 1, 50, 50]
sim_time = 2.0

cadet_path = os.getenv("CADET_PATH")
model = Cadet(Path(cadet_path) if cadet_path else None)

model.root.input.model.nunits = 3

# Inlet
model.root.input.model.unit_000.unit_type = "INLET"
model.root.input.model.unit_000.ncomp = ncomp
model.root.input.model.unit_000.inlet_type = "PIECEWISE_CUBIC_POLY"
model.root.input.model.unit_000.sec_000.const_coeff = [
    0.0,
    206,
    54.82,
    0.0,
    0.0,
    9.525,
    42.0,
    101.1,
    250.6,
    100.2,
    0.0,
    0.0001,
    112.8,
]

# CSTR
model.root.input.model.unit_001.unit_type = "CSTR"
model.root.input.model.unit_001.ncomp = ncomp
model.root.input.model.unit_001.init_liquid_volume = 1000.0
model.root.input.model.unit_001.init_c = init_c
model.root.input.model.unit_001.const_solid_volume = 0.0
model.root.input.model.unit_001.use_analytic_jacobian = 1

# Outlet
model.root.input.model.unit_002.unit_type = "OUTLET"
model.root.input.model.unit_002.ncomp = ncomp

# Return data
model.root.input["return"].split_components_data = 0
model.root.input["return"].split_ports_data = 0
model.root.input["return"].unit_000.write_solution_bulk = 1
model.root.input["return"].unit_000.write_solution_inlet = 1
model.root.input["return"].unit_000.write_solution_outlet = 1

model.root.input["return"].unit_001 = model.root.input["return"].unit_000
model.root.input["return"].unit_002 = model.root.input["return"].unit_000

# Solver
simba_time = np.array(simba_data["time"].values)
# model.root.input.solver.user_solution_times = simba_time
model.root.input.solver.user_solution_times = np.linspace(0.0, sim_time, 1000)
model.root.input.solver.sections.nsec = 1
model.root.input.solver.sections.section_times = [0.0, sim_time]
model.root.input.solver.sections.section_continuity = []

model.root.input.model.solver.gs_type = 1
model.root.input.model.solver.max_krylov = 0
model.root.input.model.solver.max_restarts = 10
model.root.input.model.solver.schur_safety = 1e-8

model.root.input.solver.time_integrator.abstol = 1e-6
model.root.input.solver.time_integrator.algtol = 1e-10
model.root.input.solver.time_integrator.reltol = 1e-6
model.root.input.solver.time_integrator.init_step_size = 1e-6
model.root.input.solver.time_integrator.max_steps = 1000000
model.root.input.solver.consistent_init_mode = 1

# Connections
model.root.input.model.connections.nswitches = 1
model.root.input.model.connections.switch_000.section = 0
q = 50
model.root.input.model.connections.switch_000.connections = [
    0, 1, -1, -1, q,
    1, 2, -1, -1, q,
]

model.root.input.model.unit_000.sec_000.lin_coeff = [0.0] * ncomp
model.root.input.model.unit_000.sec_000.quad_coeff = [0.0] * ncomp
model.root.input.model.unit_000.sec_000.cube_coeff = [0.0] * ncomp

# Reaction
model.root.input.model.unit_001.nreac_liquid = 1
model.root.input.model.unit_001.liquid_reaction_000.type = "ACTIVATED_SLUDGE_MODEL3"
model.root.input.model.unit_001.liquid_reaction_000.asm3_insi = 0.01
model.root.input.model.unit_001.liquid_reaction_000.asm3_inss = 0.03
model.root.input.model.unit_001.liquid_reaction_000.asm3_inxi = 0.04
model.root.input.model.unit_001.liquid_reaction_000.asm3_inxs = 0.03
model.root.input.model.unit_001.liquid_reaction_000.asm3_inbm = 0.07
model.root.input.model.unit_001.liquid_reaction_000.asm3_ivss_xi = 0.751879699  # not used
model.root.input.model.unit_001.liquid_reaction_000.asm3_ivss_xs = 0.555555556  # not used
model.root.input.model.unit_001.liquid_reaction_000.asm3_ivss_sto = 0.6  # not used
model.root.input.model.unit_001.liquid_reaction_000.asm3_ivss_bm = 0.704225352
model.root.input.model.unit_001.liquid_reaction_000.asm3_itss_vss_bm = 1.086956522
model.root.input.model.unit_001.liquid_reaction_000.asm3_fiss_bm_prod = 1
model.root.input.model.unit_001.liquid_reaction_000.asm3_fsi = 0.0
model.root.input.model.unit_001.liquid_reaction_000.asm3_yh_aer = 0.8
model.root.input.model.unit_001.liquid_reaction_000.asm3_yh_anox = 0.65
model.root.input.model.unit_001.liquid_reaction_000.asm3_ysto_aer = 0.8375
model.root.input.model.unit_001.liquid_reaction_000.asm3_ysto_anox = 0.7
model.root.input.model.unit_001.liquid_reaction_000.asm3_fxi = 0.2
model.root.input.model.unit_001.liquid_reaction_000.asm3_ya = 0.24
model.root.input.model.unit_001.liquid_reaction_000.asm3_kh20 = 9
model.root.input.model.unit_001.liquid_reaction_000.asm3_kx = 1
model.root.input.model.unit_001.liquid_reaction_000.asm3_ksto20 = 12
model.root.input.model.unit_001.liquid_reaction_000.asm3_mu_h20 = 3
model.root.input.model.unit_001.liquid_reaction_000.asm3_eta_hno3 = 0.5
model.root.input.model.unit_001.liquid_reaction_000.asm3_kho2 = 0.2
model.root.input.model.unit_001.liquid_reaction_000.asm3_khss = 10
model.root.input.model.unit_001.liquid_reaction_000.asm3_khno3 = 0.5
model.root.input.model.unit_001.liquid_reaction_000.asm3_khnh4 = 0.01
model.root.input.model.unit_001.liquid_reaction_000.asm3_khalk = 0.1
model.root.input.model.unit_001.liquid_reaction_000.asm3_khsto = 0.1
model.root.input.model.unit_001.liquid_reaction_000.asm3_mu_aut20 = 1.12
model.root.input.model.unit_001.liquid_reaction_000.asm3_baut20 = 0.18
model.root.input.model.unit_001.liquid_reaction_000.asm3_etah_end = 0.5
model.root.input.model.unit_001.liquid_reaction_000.asm3_etan_end = 0.5
model.root.input.model.unit_001.liquid_reaction_000.asm3_kno2 = 0.5
model.root.input.model.unit_001.liquid_reaction_000.asm3_knnh4 = 0.7
model.root.input.model.unit_001.liquid_reaction_000.asm3_knalk = 0.5
model.root.input.model.unit_001.liquid_reaction_000.asm3_t = 12
model.root.input.model.unit_001.liquid_reaction_000.asm3_bh20 = 0.33
model.root.input.model.unit_001.liquid_reaction_000.asm3_v = 1000.0
model.root.input.model.unit_001.liquid_reaction_000.asm3_io2 = 0.0

model.filename = "asm3-simba-sens-xh.h5"
model.save()
data = model.run()
model.load_from_file()
assert data.return_code == 0, f"Simulation failed: {data.error_message}"


# Get CADET simulation data
cadet_time = model.root.output.solution.solution_times
cadet_outlet = model.root.output.solution.unit_001.solution_outlet

simba_time = simba_data["time"].values
components = {
    "SS": {"cadet_idx": 1, "simba_conc": simba_data["c_ss"].values},
    # "SI": {"cadet_idx": 6, "simba_conc": simba_data["c_si"].values},
    # "XS": {"cadet_idx": 8, "simba_conc": simba_data["c_xs"].values},
    # "XI": {"cadet_idx": 7, "simba_conc": simba_data["c_xi"].values},
    "XH": {"cadet_idx": 9, "simba_conc": simba_data["c_xh"].values},
    # "XA": {"cadet_idx": 11, "simba_conc": simba_data["c_xa"].values},
    # "SNH": {"cadet_idx": 2, "simba_conc": simba_data["c_snh"].values},
    "SNO": {"cadet_idx": 3, "simba_conc": simba_data["c_sno"].values},
    # "SN2": {"cadet_idx": 4, "simba_conc": simba_data["c_sn2"].values},
}
# Get CADET simulation data
cadet_time = model.root.output.solution.solution_times
cadet_outlet = model.root.output.solution.unit_001.solution_outlet

# Plotting
fig, axes = plt.subplots(1, 3, figsize=(11, 4))
axes = axes.flatten()

cadet_conc = cadet_outlet[:, 9]
axes[0].plot(cadet_time, cadet_conc, label=f"$X_H, µ_H(20°C) = 3$")
axes[1].plot(cadet_time, cadet_conc, label="$X_H, η_{H,NO_3} = 0.5$")
axes[2].plot(cadet_time, cadet_conc, label="$X_H, K_{STO}(20°C) = 12$")
if with_sens:
    for p in [-0.75, -0.5, 0.5, 0.75]:
        f = 1.0 + p
        model.root.input.model.unit_001.liquid_reaction_000.asm3_mu_h20 = 3 * f
        model.save()
        data = model.run()
        model.load_from_file()
        assert data.return_code == 0, f"Simulation failed: {data.error_message}"
        sol = model.root.output.solution
        c_out = sol.unit_001.solution_outlet[:, 9]
        axes[0].plot(cadet_time, c_out,
                     label=f"$µ_H(20°C)$ {"+" if p > 0 else "-"} {int(abs(p * 100))} %")
        model.root.input.model.unit_001.liquid_reaction_000.asm3_mu_h20 = 3
        model.root.input.model.unit_001.liquid_reaction_000.asm3_eta_hno3 = 0.5 * f
        model.save()
        data = model.run()
        model.load_from_file()
        assert data.return_code == 0, f"Simulation failed: {data.error_message}"
        sol = model.root.output.solution
        c_out = sol.unit_001.solution_outlet[:, 9]
        axes[1].plot(cadet_time, c_out,
                     label=f"$η_{"{H,NO_3}"}$ {"+" if p > 0 else "-"} {int(abs(p * 100))} %")
        model.root.input.model.unit_001.liquid_reaction_000.asm3_eta_hno3 = 0.5
        model.root.input.model.unit_001.liquid_reaction_000.asm3_ksto20 = 12 * f
        model.save()
        data = model.run()
        model.load_from_file()
        assert data.return_code == 0, f"Simulation failed: {data.error_message}"
        sol = model.root.output.solution
        c_out = sol.unit_001.solution_outlet[:, 9]
        axes[2].plot(cadet_time, c_out,
                     label=f"$K_{"{STO}"}(20°C)$ {"+" if p > 0 else "-"} {int(abs(p * 100))} %")
        model.root.input.model.unit_001.liquid_reaction_000.asm3_ksto20 = 12

# Plot CADET vs. SIMBA#
for i, (name, data) in enumerate(components.items()):
    ax = axes[i]
    # ax.plot(simba_time, data["simba_conc"], "ro",
    #        markersize=3, label=f"SIMBA {name}")
    ax.set_xlabel("$t~/~d$")
    # ax.grid(True)
    ax.legend()

axes[0].set_ylabel("$c~/~g/m^3$")
plt.savefig(f"asm3-simba{"-sens-xh" if with_sens else ""}.pdf",
            dpi=1000, bbox_inches="tight")
plt.show()
