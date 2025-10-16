import numpy as np
import os
from pathlib import Path

from cadet import Cadet

import matplotlib.pyplot as plt

ncomp = 14
c0_omp = 1
idx_xh = 9
idx_omp = 13
# S0: 0, SS: 1, SNH: 2, SNO: 3, SN2: 4, SALK: 5, SI: 6, XI: 7, XS: 8, XH: 9, XSTO: 10, XA: 11, XMI: 12, OMP: 13
init_c = [100.0, 6750, 16, 1350, 0, 5, 100, 25, 6750, 2500, 1, 50, 50, c0_omp]
xh_in = 500.0
init_c[idx_xh] = xh_in
sim_time = 2.0
q = 0.05

cadet_path = os.getenv("CADET_PATH")
model = Cadet(Path(cadet_path) if cadet_path else None)
model.filename = "asm3-mal-grm.h5"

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
    c0_omp
]
# model.root.input.model.unit_000.sec_000.const_coeff[idx_xh] = xh_in

# GRM
model.root.input.model.unit_001.unit_type = "GENERAL_RATE_MODEL"
model.root.input.model.unit_001.ncomp = ncomp
model.root.input.model.unit_001.init_c = init_c
model.root.input.model.unit_001.use_analytic_jacobian = 1
model.root.input.model.unit_001.col_length = 2
model.root.input.model.unit_001.col_porosity = 0.5
model.root.input.model.unit_001.cross_section_area = 0.05
model.root.input.model.unit_001.col_dispersion = [0.0] * ncomp
model.root.input.model.unit_001.npartype = 1
model.root.input.model.unit_001.particle_type_000.nbound = [1] * ncomp
model.root.input.model.unit_001.particle_type_000.pore_diffusion = [
    1e-5] * ncomp
model.root.input.model.unit_001.particle_type_000.film_diffusion = [
    3e-3] * ncomp
model.root.input.model.unit_001.particle_type_000.surface_diffusion = [
    0] * ncomp
model.root.input.model.unit_001.particle_type_000.par_porosity = 0.5
model.root.input.model.unit_001.particle_type_000.par_radius = 1e-3
model.root.input.model.unit_001.particle_type_000.init_cs = [0.0] * ncomp
model.root.input.model.unit_001.particle_type_000.init_cp = init_c
model.root.input.model.unit_001.particle_type_000.discretization.spatial_method = "DG"
model.root.input.model.unit_001.particle_type_000.discretization.par_polydeg = 3
model.root.input.model.unit_001.particle_type_000.discretization.par_nelem = 1
model.root.input.model.unit_001.particle_type_000.discretization.par_disc_type = "EQUIDISTANT"
model.root.input.model.unit_001.particle_type_000.discretization.ncells = 4
# Discretization (FV)
model.root.input.model.unit_001.discretization.spatial_method = "FV"
model.root.input.model.unit_001.discretization.ncol = 10
model.root.input.model.unit_001.discretization.npar = 3
model.root.input.model.unit_001.discretization.gs_type = 1
model.root.input.model.unit_001.discretization.max_krylov = 0
model.root.input.model.unit_001.discretization.max_restarts = 10
model.root.input.model.unit_001.discretization.schur_safety = 1e-8
model.root.input.model.unit_001.discretization.use_analytic_jacobian = 1
model.root.input.model.unit_001.discretization.reconstruction = "WENO"
model.root.input.model.unit_001.discretization.weno.boundary_model = 0
model.root.input.model.unit_001.discretization.weno.weno_eps = 1e-10
model.root.input.model.unit_001.discretization.weno.weno_order = 3

# Reactions
model.root.input.model.unit_001.nreac_liquid = 2
# ASM3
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
model.root.input.model.unit_001.liquid_reaction_000.asm3_khO2 = 0.2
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

# MAL
model.root.input.model.unit_001.liquid_reaction_001.type = "MASS_ACTION_LAW"
model.root.input.model.unit_001.liquid_reaction_001.mal_kfwd = [5e-3]
model.root.input.model.unit_001.liquid_reaction_001.mal_kbwd = [0]
model.root.input.model.unit_001.liquid_reaction_001.mal_stoichiometry = [
    0.0] * ncomp
model.root.input.model.unit_001.liquid_reaction_001.mal_stoichiometry[idx_xh] = -1
model.root.input.model.unit_001.liquid_reaction_001.mal_stoichiometry[idx_omp] = -1

# Outlet
model.root.input.model.unit_002.unit_type = "OUTLET"
model.root.input.model.unit_002.ncomp = ncomp

# Return data
model.root.input["return"].split_components_data = 0
model.root.input["return"].split_ports_data = 0
model.root.input["return"].unit_000.write_solution_bulk = 1
model.root.input["return"].unit_000.write_solution_inlet = 1
model.root.input["return"].unit_000.write_solution_particle = 1
model.root.input["return"].unit_000.write_solution_outlet = 1

model.root.input["return"].unit_001 = model.root.input["return"].unit_000
model.root.input["return"].unit_002 = model.root.input["return"].unit_000

# Solver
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
model.root.input.model.connections.switch_000.connections = [
    0, 1, -1, -1, q,
    1, 2, -1, -1, q,
]

model.save()
data = model.run()
model.load_from_file()
assert data.return_code == 0, f"Simulation failed: {data.error_message}"

sol1 = model.root.output.solution
t = sol1.solution_times

# Model 2
model.root.input.model.unit_001.nreac_liquid = 1
model.root.input.model.unit_001.liquid_reaction_001 = None
# model.root.input.model.unit_000.sec_000.const_coeff[idx_xh] = 10
# model.root.input.model.unit_001.init_c[idx_xh] = 10

model.save()
data = model.run()
model.load_from_file()
assert data.return_code == 0, f"Simulation failed: {data.error_message}"

sol2 = model.root.output.solution

kfwd_fac = 2.0
xh_bulk = sol2.unit_001.solution_bulk[:, :, idx_xh]
xh_part = sol2.unit_001.solution_particle[:, :, :, idx_xh]
field_kfwd = kfwd_fac * xh_part / xh_in

# 3d Field
model.root.input.model.external.source_000.extfun_type = "LINEAR_INTERP_FIELD"
model.root.input.model.external.source_000.dimensions = [
    "TIME", "AXIAL", "PARTICLE"]
model.root.input.model.external.source_000.coord_time = t
model.root.input.model.external.source_000.coord_axial = np.linspace(
    0, 1, xh_part.shape[1])
model.root.input.model.external.source_000.coord_particle = np.linspace(
    0, 1, xh_part.shape[2])
model.root.input.model.external.source_000.data = field_kfwd.flatten()

# MAL
model.root.input.model.unit_001.liquid_reaction_000.type = "FIELD_MASS_ACTION_LAW"
model.root.input.model.unit_001.liquid_reaction_000.mal_kfwd = [0]
model.root.input.model.unit_001.liquid_reaction_000.mal_kbwd = [0]
model.root.input.model.unit_001.liquid_reaction_000.mal_stoichiometry = [
    0] * ncomp
model.root.input.model.unit_001.liquid_reaction_000.mal_stoichiometry[idx_omp] = -1
model.root.input.model.unit_001.liquid_reaction_000.mal_kfwd_extfun = 0

model.save()
data = model.run()
model.load_from_file()
assert data.return_code == 0, f"Simulation failed: {data.error_message}"

sol3 = model.root.output.solution

# Model 4: 2d field
field_kfwd = kfwd_fac * xh_bulk / xh_in
model.root.input.model.external.source_000.dimensions = ["TIME", "AXIAL"]
model.root.input.model.external.source_000.coord_axial = np.linspace(
    0, 1, xh_bulk.shape[1])
model.root.input.model.external.source_000.data = field_kfwd.flatten()

model.save()
data = model.run()
model.load_from_file()
assert data.return_code == 0, f"Simulation failed: {data.error_message}"

sol4 = model.root.output.solution

# Model 5: 1d field
field_kfwd = kfwd_fac * xh_bulk[:, -1] / xh_in
model.root.input.model.external.source_000.dimensions = ["TIME"]
model.root.input.model.external.source_000.data = field_kfwd.flatten()

model.save()
data = model.run()
model.load_from_file()
assert data.return_code == 0, f"Simulation failed: {data.error_message}"

sol5 = model.root.output.solution

t = model.root.output.solution.solution_times
c_out1 = sol1.unit_001.solution_outlet
c_out2 = sol2.unit_001.solution_outlet
c_out3 = sol3.unit_001.solution_outlet
c_out4 = sol4.unit_001.solution_outlet
c_out5 = sol5.unit_001.solution_outlet

# Plotting
fig, ax = plt.subplots(1, 2, figsize=(8, 4))
ax = ax.flatten()
# ax.set_xlabel("$t~/~d$")
# ax.grid(True)

ax[0].plot(sol1.solution_times, c_out1[:, idx_xh] /
           xh_in, label="Integ. $X_H$")
ax[0].plot(sol2.solution_times, c_out2[:, idx_xh] / xh_in,
           label="Sep. $X_H$", linestyle="dashed")
ax[0].legend()
ax[0].set_xlabel("$t~/~d$")
ax[0].set_ylabel("$c/c_0$")

ax[1].plot(sol1.solution_times, c_out1[:, idx_omp] /
           c0_omp, label="Integ. $OMP$")
ax[1].plot(sol3.solution_times, c_out3[:, idx_omp] / c0_omp,
           label="3d sep. $OMP$", linestyle="dashed")
ax[1].plot(sol4.solution_times, c_out4[:, idx_omp] / c0_omp,
           label="2d sep. $OMP$", linestyle="dashed")
ax[1].plot(sol5.solution_times, c_out5[:, idx_omp] / c0_omp,
           label="1d sep. $OMP$", linestyle="dashed")
ax[1].legend()
ax[1].set_xlabel("$t~/~d$")
# ax[1].set_ylabel("$c~/~mol/m^3$")

plt.savefig("asm3-mal-grm.pdf", dpi=1000, bbox_inches="tight")
plt.show()
