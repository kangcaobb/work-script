import parent_pkg.my_function as kcao
from pathlib import Path
import logging
import shutil
import time
#
kcao.setup_logger()
#-------------------def------------------
def modify_file(file_path, start, end):
    try:
        delta = end - start
        lines = file_path.read_text(encoding="utf-8").splitlines()
        lines[9] = f"#define number {delta}"
        if delta == 10:
            b = start + 4.5
            a = b - 2
            c = b + 2
            lines[58] = f" ax={a / 100:.2f};"
            lines[60] = f" bx={b / 100:.2f};"
            lines[62] = f" cx={c / 100:.2f};"
        elif delta == 11:
            b = start + 5
            a = b - 2
            c = b + 2
            lines[58] = f" ax={a / 100:.3f};"
            lines[60] = f" bx={b / 100:.3f};"
            lines[62] = f" cx={c / 100:.3f};"
        else:
            raise SystemExit("Unknown delta, abort!")
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}")
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
    except IndexError:
        print(f"Error: File {file_path} does not have enough lines.")
#
myfiles_path = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/myfiles/H_shape")
oosl_c_file = myfiles_path / "Optimization_of_Space_Length.c"
def main():
    #----------------------------parameters---------------------------------
    phase = "FKN"
    tau = 1141
    min_size = 544
    number = 11 # 10 or 11
    #------------------------------path-----------------------------------
    if phase == "DP":
        base_path = Path(
        f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{tau}over2336_P_INIT/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.4096_RK2_Method")
        symmetry = "P_Im3m_Symmetry"
        size = "Im3m"
    elif phase == "hex":
        base_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Phase_Boundaries/Transition_Point_from_hex_Mesophase_to_P_Mesophase/Ns.eq.4096_RK2_Method/hex_Mesophase/Tau.eq.{tau}over2336/")
        symmetry = "hex_p6mm_Symmetry"
        size = "p6mm"
    elif phase == "FKN":
        base_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Phase_Boundaries/Transition_Point_from_P_Mesophase_to_FKN_Mesophase/Ns.eq.4096_RK2_Method/FKN_Mesophase/Tau.eq.{tau}over2336/")
        symmetry = "FKN_Pm3n_Symmetry"
        size = "Pm3n"
    else:
        raise SystemExit("Unknown phase, abort!")
    logging.info(f"base_path:\n{base_path}")
    optimization_path = base_path / f"Optimization_{symmetry}"
    #--------------------fogufe_path--------------------------
    fogufe_path = optimization_path / "Fabrication_of_Groesse_und_Freie_Energie"
    fogufe_path.mkdir(parents=True, exist_ok=True)
    gufe_file = fogufe_path / "Groesse_und_Freie_Energie.dat"
    stufe_file = fogufe_path / "Stufe.dat"
    if number == 10:
        start = min_size - 4
        end = min_size + 6
    elif number == 11:
        start = min_size - 5
        end = min_size + 6
    else:
        raise SystemExit("Unknown number, abort!")
    for i in range(start,end):
        source_file = base_path / f"size{size}.eq.{i/100:.2f}Rg/RK2_SCFT_Calculations/fc_zwei.dat"
        fogufe_file = fogufe_path / f"fc_zwei_{i}.dat"
        shutil.copy2(source_file, fogufe_file)
        logging.info(f"Copied: {source_file.name}->{fogufe_file.name}")
        #---------Groesse_und_Freie_Energie.dat and Stufe.dat----------------
        lines = source_file.read_text(encoding="utf-8").splitlines()
        last_line = lines[-1]
        columns = last_line.strip().split()
        energy = float(columns[1].strip())
        if -1000.0 < energy <= -100.0:
            gufe_line = f"{i/100:.12f} {energy:18.12f}"
        elif -100.0 < energy <= -10.0:
            gufe_line = f"{i/100:.12f} {energy:18.13f}"
        elif -10.0 < energy <= -1.0:
            gufe_line = f"{i/100:.12f} {energy:18.14f}"
        elif -1.0 < energy <= -0.1:
            gufe_line = f"{i/100:.12f} {energy:18.15f}"
        elif -0.1 < energy <= 0.0:
            gufe_line = f"{i/100:.12f} {energy:23.15E}"
        elif 0.0 < energy <= 0.1:
            gufe_line = f"{i/100:.12f} {energy:23.15E}"
        elif 0.1 < energy <= 1.0:
            gufe_line = f"{i/100:.12f} {energy:18.15f}"
        elif 1.0 < energy <= 10.0:
            gufe_line = f"{i/100:.12f} {energy:18.14f}"
        elif 10.0 < energy <= 100.0:
            gufe_line = f"{i/100:.12f} {energy:18.13f}"
        elif 100.0 < energy <= 1000.0:
            gufe_line = f"{i/100:.12f} {energy:18.12f}"
        else:
            raise SystemExit("Unknown energy, abort!")
        stufe = int(columns[0].strip())
        stufe_line = f"{stufe:g}"
        gufe_file.open("a").write(gufe_line + "\n")
        stufe_file.open("a").write(stufe_line + "\n")
    # --------------------oosl_path--------------------------
    oosl_path = optimization_path / "Optimization_of_Space_Length"
    kcao.file_copy(oosl_c_file, oosl_path)
    kcao.file_copy(gufe_file, oosl_path)
    oosl_file = oosl_path / "Optimization_of_Space_Length.c"
    modify_file(oosl_file, start, end)
    cmd_oosl = "gcc -lm -o kcao Optimization_of_Space_Length.c && ./kcao"
    kcao.command_run(cmd_oosl, oosl_path)
    #----------------print-----------------
    time.sleep(1)
    size_file = oosl_path / "size_and_free_energy.dat"
    for line in size_file.read_text(encoding="utf-8").splitlines():
        print(line)

if __name__ == "__main__":
    main()