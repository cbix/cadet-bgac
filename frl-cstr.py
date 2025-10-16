from cadet import Cadet
import os
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

tmax = 100
ncomp = 1
q = 0.4

compare_const = True
plot_field = True
with_sens = False

kldf = 1e-2

cadet_path = os.getenv("CADET_PATH")
model = Cadet(Path(cadet_path) if cadet_path else None)
model.filename = "frl-cstr.h5"

model.root.input.model.nunits = 3

# Inlet
model.root.input.model.unit_000.unit_type = "INLET"
model.root.input.model.unit_000.ncomp = ncomp
model.root.input.model.unit_000.inlet_type = "PIECEWISE_CUBIC_POLY"
model.root.input.model.unit_000.sec_000.const_coeff = [1e-2]

# CSTR
model.root.input.model.unit_001.unit_type = "CSTR"
model.root.input.model.unit_001.ncomp = ncomp
model.root.input.model.unit_001.init_volume = 1
model.root.input.model.unit_001.porosity = 0.5
model.root.input.model.unit_001.init_c = ncomp * [0]
model.root.input.model.unit_001.init_q = ncomp * [0]
model.root.input.model.unit_001.flow_rate_filter = q

const_kf = 1
field_t = np.array([0, 0.2, 0.5, 0.8, 1.0]) * tmax
field_kf = np.array([0.4, 0.8, 2, 2.5, 1.2])

# Field
model.root.input.model.external.source_000.extfun_type = "LINEAR_INTERP_FIELD"
model.root.input.model.external.source_000.dimensions = ["TIME"]
model.root.input.model.external.source_000.coord_time = field_t
model.root.input.model.external.source_000.data = field_kf

# Adsorption
model.root.input.model.unit_001.nbound = ncomp * [1]
model.root.input.model.unit_001.adsorption_model = "FIELD_MULTI_COMPONENT_LDF_FREUNDLICH"
model.root.input.model.unit_001.adsorption.is_kinetic = True
model.root.input.model.unit_001.adsorption.mcldffrl_kldf = kldf
model.root.input.model.unit_001.adsorption.mcldffrl_kf = const_kf
model.root.input.model.unit_001.adsorption.mcldffrl_exp = 2.2
model.root.input.model.unit_001.adsorption.mcldffrl_a = [1]
model.root.input.model.unit_001.adsorption.mcldffrl_tau = 1e-10
# model.root.input.model.unit_001.adsorption.mcldffrl_kldf = 1e-2
model.root.input.model.unit_001.adsorption.mcldffrl_kf_extfun = -1
# model.root.input.model.unit_001.adsorption.mcldffrl_exp = 2.2
# model.root.input.model.unit_001.adsorption.mcldffrl_a = [1]
# model.root.input.model.unit_001.adsorption.mcldffrl_tau = 1e-10

# Outlet
model.root.input.model.unit_002.unit_type = "OUTLET"
model.root.input.model.unit_002.ncomp = ncomp

# Time integrator
model.root.input.solver.time_integrator.abstol = 1e-3
model.root.input.solver.time_integrator.algtol = 1e-10
model.root.input.solver.time_integrator.reltol = 1e-6
model.root.input.solver.time_integrator.init_step_size = 1e-6
model.root.input.solver.time_integrator.max_steps = 1000000

# Sections and Switches
model.root.input.solver.sections.nsec = 1
model.root.input.solver.sections.section_times = [0, tmax]
model.root.input.solver.sections.section_continuity = []
model.root.input.solver.user_solution_times = np.linspace(0, tmax, 1000)
model.root.input.model.connections.nswitches = 1
model.root.input.model.connections.switch_000.section = 0
model.root.input.model.connections.switch_000.connections = [
    0, 1, -1, -1, q,
    1, 2, -1, -1, q,
]

# Solver settings
model.root.input.model.solver.gs_type = 1
model.root.input.model.solver.max_krylov = 0
model.root.input.model.solver.max_restarts = 10
model.root.input.model.solver.schur_safety = 1e-8

# Store solution
model.root.input["return"].split_components_data = False
model.root.input["return"].split_ports_data = 0

model.root.input["return"].unit_000.write_solution_inlet = 1
model.root.input["return"].unit_000.write_solution_outlet = 1
model.root.input["return"].unit_000.write_solution_bulk = 1
model.root.input["return"].unit_000.write_solution_particle = 1
model.root.input["return"].unit_000.write_solution_solid = 1
model.root.input["return"].unit_000.write_solution_flux = 1
model.root.input["return"].unit_000.write_solution_volume = 1
model.root.input["return"].unit_000.write_coordinates = 1
model.root.input["return"].unit_000.write_sens_outlet = 1

model.root.input["return"].unit_001 = model.root.input["return"].unit_000
model.root.input["return"].unit_002 = model.root.input["return"].unit_000

model.save()
data = model.run()
model.load_from_file()
assert data.return_code == 0, f"Simulation failed: {data.error_message}"
sol1 = model.root.output.solution

# Second simulation run

model.root.input.model.unit_001.adsorption.mcldffrl_kf_extfun = 0

model.root.input.sensitivity.nsens = 1
model.root.input.sensitivity.sens_method = "ad1"
model.root.input.sensitivity.param_000.sens_unit = 1
model.root.input.sensitivity.param_000.sens_name = "MCLDFFRL_KLDF"
# model.root.input.sensitivity.param_000.sens_name = "INIT_VOLUME"
model.root.input.sensitivity.param_000.sens_comp = 0
model.root.input.sensitivity.param_000.sens_partype = -1
model.root.input.sensitivity.param_000.sens_reaction = -1
model.root.input.sensitivity.param_000.sens_boundphase = -1
model.root.input.sensitivity.param_000.sens_section = -1

model.save()
data = model.run()
model.load_from_file()
assert data.return_code == 0, f"Simulation failed: {data.error_message}"
sol2 = model.root.output.solution
sens2 = model.root.output.sensitivity

t = sol1.solution_times
c_in1 = sol1.unit_000.solution_inlet
c1 = sol1.unit_002.solution_outlet
c_in2 = sol2.unit_000.solution_inlet
c2 = sol2.unit_002.solution_outlet

fig, ax1 = plt.subplots(figsize=(4, 4))
ax1.set_xlabel("$t~/~s$")
ax1.set_ylabel("$c/c_0$")
if compare_const:
    ax1.plot(t, c1 / c_in1)
ax1.plot(t, c2 / c_in2, label=("$k_{ldf}$" if with_sens else None))

if with_sens:
    for p in [-0.75, -0.5, 0.5, 0.75]:
        f = 1.0 + p
        # model.root.input.model.external.source_000.data = field_kf * f
        model.root.input.model.unit_001.adsorption.mcldffrl_kldf = kldf * f
        model.save()
        data = model.run()
        model.load_from_file()
        assert data.return_code == 0, f"Simulation failed: {data.error_message}"
        sol = model.root.output.solution
        c_in = sol.unit_000.solution_inlet
        c_out = sol.unit_002.solution_outlet
        ax1.plot(t, c_out / c_in,
                 label=f"$k_{'{ldf}'}$ {"+" if p > 0 else "-"} {int(abs(p * 100))} %")

ax1.legend()

if plot_field:
    # plot kD param
    ax2 = ax1.twinx()
    ax2.set_ylabel("$k_F~/~m^{3/n}_{MP}~m^{-3}_{SP}~mol^{1-1/n}$")
    if compare_const:
        ax2.plot([0, tmax], [const_kf, const_kf], linestyle=":")
    ax2.plot(field_t, field_kf, linestyle=":")
    ax2.tick_params(axis="y")

plt.savefig(f"frl-cstr{"-sens" if with_sens else ""}.pdf",
            dpi=1000, bbox_inches="tight")
plt.show()
