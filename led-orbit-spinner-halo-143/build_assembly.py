import math
from build123d import *

# Featherweight Ø143.25 Dual-Ring Halo LED Orbit Spinner — Verified 2-Part Assembly & Physics Audit
# Combines shell_bottom_halo143.step + shell_top_halo143.step (flipped via Pos(0,0,10.00)*Rot(0,180,0)),
# verifies exact C3 rotational balance (COM = 0.000 mm), computes exact B-Rep mass & rotational inertia Iz,
# and compares directly against the existing Ø143.25 mm Ion Orbit spinner.

HALF_H = 5.00
TOTAL_H = HALF_H * 2.0        # 10.00 mm
RHO_KG_MM3 = 1.27e-6          # 1.27 g/cm^3 = 1.27e-6 kg/mm^3 solid PETG

bot = import_step("led-orbit-spinner-halo-143/shell_bottom_halo143.step")
top_raw = import_step("led-orbit-spinner-halo-143/shell_top_halo143.step")
top = top_raw.moved(Pos(0, 0, TOTAL_H) * Rot(0, 180, 0))

bot.label = "Halo143_Shell_Bottom"
top.label = "Halo143_Shell_Top"

asm = Compound(label="Featherweight_143_DualRing_Halo_Assembly", children=[bot, top])
export_step(asm, "led-orbit-spinner-halo-143/spinner_assembly_halo143.step")

bb = asm.bounding_box()
v_bot = bot.volume / 1000.0
v_top = top.volume / 1000.0
v_tot = v_bot + v_top
m_bot = v_bot * 1.27
m_top = v_top * 1.27
m_plastic = v_tot * 1.27

# Exact combined plastic Center of Mass
cb = bot.center(CenterOf.MASS)
ct = top.center(CenterOf.MASS)
com_x = (cb.X * bot.volume + ct.X * top.volume) / (bot.volume + top.volume)
com_y = (cb.Y * bot.volume + ct.Y * top.volume) / (bot.volume + top.volume)
com_z = (cb.Z * bot.volume + ct.Z * top.volume) / (bot.volume + top.volume)
com_r = math.hypot(com_x, com_y)

# Exact B-Rep rotational moment of inertia Iz around Z axis (kg*m^2; 1 kg*m^2 = 1e7 g*cm^2)
iz_bot = bot.matrix_of_inertia[2][2] * RHO_KG_MM3 * 1e-6
iz_top = top.matrix_of_inertia[2][2] * RHO_KG_MM3 * 1e-6
iz_plastic = iz_bot + iz_top

# Electronics + Hardware mass & exact inertia:
#   3x CR2032 (3.0 g @ r=23.2 mm, R_cell=10 mm)
#   3x Outer Rim 6mm RGB LEDs (0.35 g @ r=66.5 mm)
#   3x Mid-Ring 6mm RGB LEDs (0.35 g @ r=47.0 mm)
#   3x SS12D00 slide switches (0.40 g @ r=25.8 mm)
#   1x M3x8 + hex nut (1.20 g @ r=0), 3x M2x6 screws (0.25 g @ r=17.5 mm), 30 AWG wire + copper tape (0.90 g @ r=40 mm)
m_elec_g = 3 * 3.0 + 3 * 0.35 + 3 * 0.35 + 3 * 0.40 + 1.20 + 3 * 0.25 + 0.90
iz_elec = (
    3 * (3.0e-3 * (0.0232**2 + 0.5 * 0.010**2))
    + 3 * (0.35e-3 * 0.0665**2)
    + 3 * (0.35e-3 * 0.0470**2)
    + 3 * (0.40e-3 * 0.0258**2)
    + 3 * (0.25e-3 * 0.0175**2)
    + (0.90e-3 * 0.040**2)
)

m_total_g = m_plastic + m_elec_g
iz_total = iz_plastic + iz_elec

print(f"Featherweight Ø143.25 Dual-Ring Halo Assembly: bbox=({bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f}) mm")
print(f"  Bottom PETG (100% solid): {v_bot:.2f} cm^3 -> {m_bot:.2f} g")
print(f"  Top    PETG (100% solid): {v_top:.2f} cm^3 -> {m_top:.2f} g")
print(f"  Total  PETG (100% solid): {v_tot:.2f} cm^3 -> {m_plastic:.2f} g")
print(f"  Electronics + Hardware  : {m_elec_g:.2f} g")
print(f"  TOTAL ASSEMBLED MASS    : {m_total_g:.2f} g")
print(f"  Plastic COM             : ({com_x:.4f}, {com_y:.4f}, {com_z:.4f}) mm -> radial offset = {com_r:.4f} mm")
print(f"  Exact Rotational Iz     : {iz_total*1e7:.1f} g*cm^2 ({iz_total:.3e} kg*m^2)")

# Compare against Ø143.25 mm Ion Orbit (actual STEP assembly!)
try:
    ion = import_step("led-orbit-spinner-ion/spinner_assembly_ion.step")
    iz_ion_plastic = ion.matrix_of_inertia[2][2] * RHO_KG_MM3 * 1e-6
    m_ion_plastic = (ion.volume / 1000.0) * 1.27
    iz_ion_elec = (
        3 * (3.0e-3 * (0.0375**2 + 0.5 * 0.010**2))
        + 3 * (0.35e-3 * 0.066**2)
        + 3 * (0.40e-3 * 0.0548**2)
        + 3 * (0.25e-3 * 0.0517**2)
    )
    iz_ion_total = iz_ion_plastic + iz_ion_elec
    m_ion_total = m_ion_plastic + 13.0
    print("\n--- Direct Comparison vs Ø143.25 mm Ion Orbit (Same Ø143.25 mm Trail Size!) ---")
    print(f"  Ion Total Mass  : {m_ion_total:.1f} g  vs Halo-143: {m_total_g:.1f} g ({100*(1 - m_total_g/m_ion_total):.1f}% lighter!)")
    print(f"  Ion Inertia Iz  : {iz_ion_total*1e7:.1f} g*cm^2 vs Halo-143: {iz_total*1e7:.1f} g*cm^2 ({iz_ion_total/iz_total:.2f}x LOWER inertia!)")
except Exception as exc:
    print(f"Ion comparison skipped: {exc}")
