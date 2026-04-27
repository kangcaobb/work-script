import parent_pkg.my_function as kcao
from pathlib import Path
import logging
import shutil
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
        elif delta == 11:
            b = start + 5
        else:
            raise SystemExit("Unknown delta, abort!")
        a = b - 2
        c = b + 2
        lines[58] = f" ax={a / 100:.2f};"
        lines[60] = f" bx={b / 100:.2f};"
        lines[62] = f" cx={c / 100:.2f};"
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
    dirname = "DG" #LAM, hex, DG
    min_size = 602
    number = 10 # 10 or 11
    fb = 51
    chi = 36
    network = "B" #哪个组分形成网络
    #------------------------------path-----------------------------------
    if dirname == "hex":
        symmetry = f"hex_{network}_p6mm"
        symmetry_opt = "hex_p6mm"
        size_name = "p6mm"
    elif dirname == "DG":
        symmetry = f"D3F_{network}_Ia3d"
        symmetry_opt = "D3F_Ia3d"
        size_name = "Ia3d"
    elif dirname == "LAM":
        symmetry = "LAM"
        symmetry_opt = "LAM"
        size_name = "LAM"
    else:
        # 兜底，避免未定义
        symmetry = "UNKNOWN"
        symmetry_opt = "UNKNOWN"
        size_name = "UNKNOWN"
    if symmetry == "UNKNOWN":
        raise SystemExit("Unknown symmetry, abort!")
    base_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/H_Shaped_AC_B_CA/chi_ab_ac_bc_dp.eq.{chi:.1f}/Proportion.eq.6over4/FaiA_FaiB_FaiC.eq.0.{600-6*fb}_0.{fb}0_0.{400-4*fb}/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.2000_RK2_Method/{symmetry}_Symmetry")
    logging.info(f"base_path:\n{base_path}")
    optimization_path = base_path / f"Optimization_{symmetry_opt}_Symmetry"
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
        source_file = base_path / f"size{size_name}.eq.{i/100:.2f}Rg/RK2_SCFT_Calculations/fc_zwei.dat"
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
    kcao.execute_command(cmd_oosl, oosl_path)


if __name__ == "__main__":
    main()