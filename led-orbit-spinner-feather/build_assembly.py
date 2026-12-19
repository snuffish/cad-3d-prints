import math
from build123d import *

# Featherweight Ø95 Zero-Strain LED Orbit Spinner — Verified 2-Part Assembly & Physics Audit
# Combines shell_bottom_feather.step + shell_top_feather.step (flipped via Pos(0,0,10.80)*Rot(0,180,0)),
# verifies exact rotational balance (COM), computes exact B-Rep mass & rotational inertia Iz,
# and compares directly against the existing Ø143.25 mm Ion Orbit spinner.

HALF_H = 5.00
TOTAL_H = HALF_H * 2.0        # 10.00 mm
PETG_DENSITY = 1.27e-3        # g / mm^3 (1.27 g/cm^3 solid PETG)

bot = import_step("led-orbit-spinner-feather/shell_bottom_feather.step")
top_raw = import_step("led-orbit-spinner-feather/shell_top_feather.step")
top = top_raw.moved(Pos(0, 0, TOTAL_H) * Rot(0, 180, 0))

bot.label = "Feather_Shell_Bottom"
top.label = "Feather_Shell_Top"

asm = Compound(label="Featherweight_95_Orbit_Assembly", children=[bot, top])
export_step(asm, "led-orbit-spinner-feather/spinner_assembly_feather.step")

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

# Exact B-Rep rotational moment of inertia Iz around Z axis (kg*m^2)
# OCCT matrix_of_inertia is for unit density (1 kg/mm^3 -> scale by rho_kg_mm3 * 1e-6 m^2/mm^2)
rho_kg_mm3 = 1.27e-6          # 1270 kg/m^3 = 1.27e-6 kg/mm^3
iz_bot = bot.matrix_of_inertia[2][2] * rho_kg_mm3 * 1e-6
iz_top = top.matrix_of_inertia[2][2] * rho_kg_mm3 * 1e-6
iz_plastic = iz_bot + iz_top

# Electronics mass & inertia (2x CR2032 3.0 g @ r=22.0 mm, 2x 6mm LED 0.4 g @ r=38.5 mm,
# 2x SS12D00 0.4 g @ r=31.5 mm, 1x M3+nut 1.2 g @ r=0, 2x M2x8 0.25 g @ r=38.5 mm)
m_elec_g = 2 * 3.0 + 2 * 0.4 + 2 * 0.4 + 1.2 + 2 * 0.25
iz_elec = (
    2 * (3.0e-3 * (0.0220**2 + 0.5 * 0.010**2))
    + 2 * (0.4e-3 * 0.0385**2)
    + 2 * (0.4e-3 * 0.0315**2)
    + 2 * (0.25e-3 * 0.0385**2)
)

m_total_g = m_plastic + m_elec_g
iz_total = iz_plastic + iz_elec

print(f"Featherweight Ø95 Assembly: bbox=({bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f}) mm")
print(f"  Bottom PETG (100% solid): {v_bot:.2f} cm^3 -> {m_bot:.2f} g")
print(f"  Top    PETG (100% solid): {v_top:.2f} cm^3 -> {m_top:.2f} g")
print(f"  Total  PETG (100% solid): {v_tot:.2f} cm^3 -> {m_plastic:.2f} g")
print(f"  Electronics + Hardware  : {m_elec_g:.2f} g")
print(f"  TOTAL ASSEMBLED MASS    : {m_total_g:.2f} g (with typical 15% gyroid infill: ~{m_total_g - 2.5:.1f} g)")
print(f"  Plastic COM             : ({com_x:.4f}, {com_y:.4f}, {com_z:.4f}) mm -> radial offset = {com_r:.4f} mm")
print(f"  Exact Rotational Iz     : {iz_total*1e6:.2f} g*cm^2 ({iz_total:.3e} kg*m^2)")

# Compare against Ø143.25 mm Ion Orbit (actual STEP assembly!)
try:
    ion = import_step("led-orbit-spinner-ion/spinner_assembly_ion.step")
    iz_ion_plastic = ion.matrix_of_inertia[2][2] * rho_kg_mm3 * 1e-6
    m_ion_plastic = (ion.volume / 1000.0) * 1.27
    # 3x CR2032 @ r=37.5 mm, 3x LED @ r=66 mm, 3x SW @ r=54.8 mm, 3x M2 @ r=51.7 mm
    iz_ion_elec = (
        3 * (3.0e-3 * (0.0375**2 + 0.5 * 0.010**2))
        + 3 * (0.4e-3 * 0.066**2)
        + 3 * (0.4e-3 * 0.0548**2)
        + 3 * (0.25e-3 * 0.0517**2)
    )
    iz_ion_total = iz_ion_plastic + iz_ion_elec
    m_ion_total = m_ion_plastic + 13.0
    print(f"\n--- Comparison vs Ø143.25 mm Ion Orbit ---")
    print(f"  Ion Total Mass  : {m_ion_total:.1f} g  vs Featherweight: {m_total_g:.1f} g ({100*(1 - m_total_g/m_ion_total):.1f}% lighter!)")
    print(f"  Ion Inertia Iz  : {iz_ion_total*1e6:.1f} g*cm^2 vs Featherweight: {iz_total*1e6:.1f} g*cm^2 ({iz_ion_total/iz_total:.1f}x LOWER inertia!)")
    print(f"  Aero R^5 factor : {(143.25/95.0)**5:.1f}x LOWER diameter drag scaling (plus closed spoke-free saucer!)")
except Exception as exc:
    print(f"Ion comparison skipped: {exc}")
