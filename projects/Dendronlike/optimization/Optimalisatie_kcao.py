import parent_pkg.my_function as kcao
from pathlib import Path
import time
import logging
import shutil
#
log_path = Path(__file__).with_suffix('.log')
kcao.setup_logger(log_file=str(log_path), mode='a')
#
def modify_SCFT_file(file_path, fa, i, chi):
    file_path = Path(file_path)
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        lines[10] = f"integer,parameter::e1bt_chain_length_a={fa * 10 // 24}"
        lines[12] = f"integer,parameter::z2bt_chain_length_a={fa // 24}"
        lines[14] = f"integer,parameter::d3bt_chain_length_a={fa // 24}"
        lines[16] = f"integer,parameter::v4bt_chain_length_a={fa // 24}"
        lines[18] = f"integer,parameter::f5bt_chain_length_b={(4096 - fa) // 16}"
        if len(str(i)) == 2:
            lines[184] = f"space_length_x={i/10:.01f}d0"
        elif len(str(i)) == 3:
            lines[184] = f"space_length_x={i/100:.02f}d0"
        else:
            lines[184] = f"space_length_x={i}d0"
        lines[196] = f"chi_ab_dp={chi}.d0"
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----{i}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")
    except Exception as e:
        logging.error(f"Unexpected error: {e}", exc_info=True)
#
def modify_optimization_file(file_path, start, end):
    try:
        delta = end - start
        lines = file_path.read_text(encoding="utf-8").splitlines()
        lines[9] = f"#define number {delta}"
        if delta == 10:
            b = start + 4.5
            a = b - 2
            c = b + 2
            lines[58] = f" ax={a / 100:.3f};"
            lines[60] = f" bx={b / 100:.3f};"
            lines[62] = f" cx={c / 100:.3f};"
        elif delta == 11:
            b = start + 5
            a = b - 2
            c = b + 2
            lines[58] = f" ax={a / 100:.2f};"
            lines[60] = f" bx={b / 100:.2f};"
            lines[62] = f" cx={c / 100:.2f};"
        else:
            raise SystemExit("Unknown delta, abort!")
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}, a,b,c = {a},{b},{c} ")
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
    except IndexError:
        print(f"Error: File {file_path} does not have enough lines.")
#
def SCFT_Compute(fa, chi, chi_2, length_2, i):
    #------parameters------
    logging.info(f"fa = {fa}, chi = {chi}, chi_2 = {chi_2}, length_2 = {length_2}, i = {i}")
    #----------path----------
    base_path = Path(
        f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/Optimization/")
    work_path = base_path / f"FaiA.eq.{fa}over4096_P_INIT/chi_ab_dp.eq.{chi}.0/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.4096_RK2_Method"
    optimalisatie_path = work_path / f"Optimalisatie_D6F_P_Im3m_Symmetry"
    optimization_path = work_path / f"Optimization_D6F_P_Im3m_Symmetry"
    optimierung_path = work_path / f"Optimierung_D6F_P_Im3m_Symmetry"
    if len(str(i)) == 2:
        target_path = optimalisatie_path / f"sizeIm3m.eq.{i/10:.1f}Rg"
    elif len(str(i)) == 3:
        target_path = work_path / f"sizeIm3m.eq.{i/100:.2f}Rg"
    elif i == 0:
        target_path = optimierung_path
        #get i value
        opt_size_file = optimization_path / "Optimization_of_Space_Length/size_and_free_energy.dat"
        lines = Path(opt_size_file).read_text(encoding="utf-8").splitlines()
        for line in lines:
            line = line.strip()
            if line.startswith("size="):
                i = float(line.split("=", 1)[1].strip())
                break
        logging.info(f"i={i}")
    else:
        raise ValueError(f"error i ------i={i}")
    logging.info(f"target path:\n{target_path}")
    if length_2 == 0:
        fff_dat_path = base_path / f"FaiA.eq.{fa}over4096_P_INIT/chi_ab_dp.eq.{chi_2}.0/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.4096_RK2_Method/Optimierung_D6F_P_Im3m_Symmetry"
    else:
        fff_dat_path = base_path / f"FaiA.eq.{fa}over4096_P_INIT/chi_ab_dp.eq.{chi}.0/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.4096_RK2_Method/sizeIm3m.eq.{length_2/100:.2f}Rg"
    anfangs_files = [
        ("final_density_field_a.dat", "Anfangs_Density_Field_a.dat"),
        ("final_density_field_b.dat", "Anfangs_Density_Field_b.dat"),
        ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
        ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat")
    ]
    f90_file = Path(
        "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/public_files/optimization/Dendron_Like_A1A2A4A8B16_Block_Copolymer_Melt_SCFT_RK2_Pseudo_Spectral_Method_OpenMP_CPU_Computation.f90")
    #-----------final_density_field-------
    kcao.rename_copy(fff_dat_path, target_path, anfangs_files)
    #--------f90_file---------
    kcao.file_copy(f90_file, target_path)
    #-------------modify--------------
    target_f90_file = target_path / f90_file.name
    modify_SCFT_file(target_f90_file, fa, i, chi)
    #--------------sh-------------
    kcao_sh = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/public_files/optimization/kcao.sh")
    kcao.file_copy(kcao_sh, target_path)
    #---------------cmd-------------
    cmd_sh = f"chmod +x ./kcao.sh && ./kcao.sh kcao 6"
    kcao.command_popen(cmd_sh, target_path)
#
def optimization(fa, chi, min_size, number):
    #----------------------------parameters---------------------------------
    # fa = 3024
    # min_size = 370
    # number = 11 # 10 or 11
    logging.info(f"fa={fa}, min_size={min_size}, number={number}")
    #------------------------------path-----------------------------------
    myfiles_path = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/myfiles")
    oosl_c_file = myfiles_path / "Optimization_of_Space_Length.c"
    base_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/Optimization/FaiA.eq.{fa}over4096_P_INIT/chi_ab_dp.eq.{chi}.0/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.4096_RK2_Method/")
    logging.info(f"base_path:\n{base_path}")
    optimization_path = base_path / f"Optimization_D6F_P_Im3m_Symmetry"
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
        source_file = base_path / f"sizeIm3m.eq.{i/100:.2f}Rg/fc_zwei.dat"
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
    modify_optimization_file(oosl_file, start, end)
    cmd_oosl = "gcc -o kcao Optimization_of_Space_Length.c -lm && ./kcao"
    kcao.command_run(cmd_oosl, oosl_path)
    #----------------print-----------------
    time.sleep(1)
    size_file = oosl_path / "size_and_free_energy.dat"
    for line in size_file.read_text(encoding="utf-8").splitlines():
        print(line)
#
def main():
    fa = 3072
    chi = 169
    chi_2 = 168
    length_2 = 375 #0:从chi_2的Optimierung中读取;
    mode = 0
    if mode == 0:#optimalisatie
        for i in range(372, 375):
            SCFT_Compute(fa, chi, chi_2, length_2, i)
            time.sleep(15)
    elif mode == 1:#optimization
        min_size = 376
        number = 11
        optimization(fa, chi, min_size, number)
    elif mode == 2:#optimierung
        i = 0  # i=0:optimierung;
        SCFT_Compute(fa, chi, chi_2, length_2, i)
        time.sleep(10)
    else:
        logging.error("Unknown mode")

if __name__ == "__main__":
    main()