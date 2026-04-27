import parent_pkg.my_function as kcao
from pathlib import Path
import time
import logging
import shutil
#
kcao.setup_logger()
#
def modify_rk2_file(file_path, name, i, signal, ratio, fb):
    file_path = Path(file_path)
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        if name == "SCSplusC":
            lines[78] = f" nblok=32;"
            lines[82] = f" nthread=32;"
            lines[84] = f" ngrid_x=32;"
            lines[86] = f" ngrid_y=32;"
            lines[88] = f" ngrid_z=32;"
        elif name == "KP_I" or name == "8.8.4_2":
            lines[78] = f" nblok={64*ratio*4 // 1024};"
            if (64 * ratio * 4 // 1024) <= 16:
                lines[82] = f" nthread=16;"
            else:
                lines[82] = f" nthread=32;"
            lines[84] = f" ngrid_x=64;"
            lines[86] = f" ngrid_y={ratio};"
            lines[88] = f" ngrid_z=4;"
        elif name == "KP_II":
            lines[78] = f" nblok={128*ratio*4 // 1024};"
            if (128 * ratio * 4 // 1024) <= 16:
                lines[82] = f" nthread=16;"
            else:
                lines[82] = f" nthread=32;"
            lines[84] = f" ngrid_x=128;"
            lines[86] = f" ngrid_y={ratio};"
            lines[88] = f" ngrid_z=4;"
        elif name == "Q220_CA":
            lines[78] = f" nblok=256;"
            lines[82] = f" nthread=256;"
            lines[84] = f" ngrid_x=64;"
            lines[86] = f" ngrid_y=64;"
            lines[88] = f" ngrid_z=64;"
        elif name == "12.6.4":
            lines[78] = f" nblok=28;"
            lines[82] = f" nthread=32;"
            lines[84] = f" ngrid_x=64;"
            lines[86] = f" ngrid_y=112;"
            lines[88] = f" ngrid_z=4;"
        elif name == "8.8.4":
            lines[78] = f" nblok=16;"
            lines[82] = f" nthread=16;"
            lines[84] = f" ngrid_x=64;"
            lines[86] = f" ngrid_y=64;"
            lines[88] = f" ngrid_z=4;"
        elif name == "10.6.4" or name == "8.6.4":
            lines[78] = f" nblok={64*ratio*4 // 1024};"
            if (64 * ratio * 4 // 1024) <= 16:
                lines[82] = f" nthread=16;"
            else:
                lines[82] = f" nthread=32;"
            lines[84] = f" ngrid_x=64;"
            lines[86] = f" ngrid_y={ratio};"
            lines[88] = f" ngrid_z=4;"
        else:
            raise SystemExit("Unknown dirname, abort!")
        lines[90] = f" chain_length_a={400*(1-fb)//2:.0f};"
        lines[92] = f" chain_length_b={1000*fb:.0f};"
        lines[94] = f" chain_length_c={600*(1-fb)//2:.0f};"
        lines[98] = f" signal={signal};"
        if len(str(i)) == 2:
            lines[110] = f" space_length_x={i/10:.1f};"
        elif len(str(i)) == 3:
            lines[110] = f" space_length_x={i/100:.2f};"
        else:
            lines[110] = f" space_length_x={i};"
        lines[112] = f" space_length_y=((double)(ngrid_y)/(double)(ngrid_x))*space_length_x;"
        lines[114] = f" space_length_z=((double)(ngrid_z)/(double)(ngrid_x))*space_length_x;"
        lines[130] = f" chi_ab_dp=50.0;"
        lines[132] = f" chi_ac_dp=75.0;"
        lines[134] = f" chi_bc_dp=50.0;"
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----{name}------->{i}")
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
        logging.info(f"Modified {file_path.name}, a,b,c = {a/100},{b/100},{c/100} ")
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
    except IndexError:
        print(f"Error: File {file_path} does not have enough lines.")
#
def rk2_compute(name, i, cvd, ratio, signal, fb):
    if name == "SCSplusC":
        n_rk2 = 32
        structure = "SCSplusC"
        size = "sizePm3m"
        opt_symmetry = "SCSplusC_Pm3m"
    elif name == "KP_I" or name == "8.8.4_2":
        if (64 * ratio * 4 // 1024) <= 16:
            n_rk2 = 16
        else:
            n_rk2 = 32
        structure = f"{name}/Ratio.eq.{ratio}over64"
        size = f"size{name}"
        opt_symmetry = name
    elif name == "KP_II":
        if (128*ratio*4 // 1024) <= 16:
            n_rk2 = 16
        else:
            n_rk2 = 32
        structure = f"KP_II/Ratio.eq.{ratio}over64"
        size = "sizeKP_II"
        opt_symmetry = "KP_II"
    elif name == "Q220_CA":
        n_rk2 = 256
        structure = "Q220_CA"
        size = "sizeI43d"
        opt_symmetry = "Q220_I43d"
    elif name == "12.6.4":
        n_rk2 = 32
        structure = "12.6.4_Tiling_Patterns"
        size = "12.6.4"
        opt_symmetry = "12.6.4"
    elif name == "8.8.4":
        n_rk2 = 16
        structure = "8.8.4_Tiling_Patterns"
        size = "8.8.4"
        opt_symmetry = "8.8.4"
    elif name == "10.6.4" or name == "8.6.4":
        if (64*ratio*4 // 1024) <= 16:
            n_rk2 = 16
        else:
            n_rk2 = 32
        structure = f"{name}_Tiling_Patterns/Ratio.eq.{ratio}over64"
        size = f"size{name}"
        opt_symmetry = name
    else:
        raise SystemExit("Unknown name, abort!")
    base_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/H_Shaped_AC_B_CA/chi_ab_dp_chi_ac_dp_chi_bc_dp.eq.50.0_75.0_50.0/Proportion.eq.4over6/FaiA_FaiB_FaiC.eq.{(1-fb)*2/5:0.3f}_{fb:0.3f}_{(1-fb)*3/5:0.3f}/Ns.eq.1000_RK2_Method/")
    work_path = base_path / f"{structure}"
    optimalisatie_path = work_path / f"Optimalisatie_{opt_symmetry}_Symmetry"
    optimization_path = work_path / f"Optimization_{opt_symmetry}_Symmetry"
    optimierung_path = work_path / f"Optimierung_{opt_symmetry}_Symmetry"
    if len(str(i)) == 2:
        target_path = optimalisatie_path / f"{size}_eq_{i/10:.1f}Rg"
    elif len(str(i)) == 3:
        target_path = work_path / f"{size}_eq_{i/100:.2f}Rg"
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
    #---------------------------------Fabrication_of_Initial_Guesses-----------------------------------
    foig_path = work_path / "Fabrication_of_Initial_Guesses"
    # if signal == 0:
    #     foidf_f90 = base_path / f"{name}/Fabrication_of_Initial_Density_Fields.f90"
    #     kcao.file_copy(foidf_f90, foig_path)
    #     target_foidf_f90 = foig_path / "Fabrication_of_Initial_Density_Fields.f90"
    #     lines = target_foidf_f90.read_text(encoding="utf-8").splitlines()
    #     lines[6] = f"integer,parameter::ngrid_y={ratio}"
    #     target_foidf_f90.write_text("\n".join(lines), encoding="utf-8")
    #     logging.info(f"modify Fabrication_of_Initial_Density_Fields.f90 ------> ratio={ratio}")
    #     cmd_f90 = "ifx Fabrication_of_Initial_Density_Fields.f90 -o kcao && nohup ./kcao&"
    #     kcao.command_run(cmd_f90, foig_path)
    #     time.sleep(3)
    #---------------Fabrication_of_Parameters_for_RK2_SCFT_Calculations------------------
    size_path = target_path
    fop_path = size_path / "Fabrication_of_Parameters_for_RK2_SCFT_Calculations"
    fop_c = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/H_Shaped_AC_B_CA/public_files/Fabrication_of_Parameters_for_RK2_SCFT_Calculations.c")
    kcao.file_copy(fop_c, fop_path)
    target_fop_file = fop_path / "Fabrication_of_Parameters_for_RK2_SCFT_Calculations.c"
    modify_rk2_file(target_fop_file, name, i, signal, ratio, fb)
    cmd_c = "gcc Fabrication_of_Parameters_for_RK2_SCFT_Calculations.c -o kcao && ./kcao"
    kcao.command_run(cmd_c, fop_path)
    time.sleep(3)
    #-----------------------------RK2_SCFT_Calculations------------------------
    rk2_path = size_path / "RK2_SCFT_Calculations"
    rk2_program = Path(
        f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/H_Shaped_AC_B_CA/Computer_Codes/00_Initial_Equilibrium_Mesophase/Pseudo_Spectral_Method/RK2_{n_rk2:03d}/AC_B_CA_SCFT_RK2_{n_rk2:03d}")
    if signal == 1:
        fb_2 = fb - 0.01
        anfangs_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/H_Shaped_AC_B_CA/chi_ab_dp_chi_ac_dp_chi_bc_dp.eq.50.0_75.0_50.0/Proportion.eq.4over6/FaiA_FaiB_FaiC.eq.{(1-fb_2)*2/5:0.3f}_{fb_2:0.3f}_{(1-fb_2)*3/5:0.3f}/Ns.eq.1000_RK2_Method/{structure}/Optimierung_{opt_symmetry}_Symmetry/RK2_SCFT_Calculations/")
        anfangs_files = [
            ("final_density_field_a.dat", "Anfangs_Density_Field_a.dat"),
            ("final_density_field_b.dat", "Anfangs_Density_Field_b.dat"),
            ("final_density_field_c.dat", "Anfangs_Density_Field_c.dat"),
            ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
            ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat"),
            ("final_fluctuating_field_c.dat", "Anfangs_Fluctuating_Field_c.dat")
        ]
        kcao.rename_copy(anfangs_path, rk2_path, anfangs_files)
    elif signal == 0:
        anfangs_path = foig_path
        anfangs_files = [
            "Anfangs_Density_Field_a.dat",
            "Anfangs_Density_Field_b.dat",
            "Anfangs_Density_Field_c.dat"
        ]
        kcao.copy_list_files(anfangs_path, rk2_path, anfangs_files)
    else:
        raise SystemExit("Unknown signal, abort!")
    para_files = ["Integer_Parameters.dat", "Real_Parameters.dat"]
    kcao.copy_list_files(fop_path, rk2_path, para_files)
    kcao.file_copy(rk2_program, rk2_path)
    cmd_rk2 = f"CUDA_VISIBLE_DEVICES={cvd} ./AC_B_CA_SCFT_RK2_{n_rk2:03d}"
    kcao.command_run(cmd_rk2, rk2_path)

    return rk2_path
#
def optimization(name, min_size, number, ratio, fb):
    #----------------------------parameters---------------------------------
    if name == "SCSplusC":
        size = "sizePm3m"
        symmetry_opt = "SCSplusC_Pm3m"
        structure = "SCSplusC"
    elif name in {"KP_I","KP_II","8.8.4_2"}:
        size = f"size{name}"
        symmetry_opt = name
        structure = f"{name}/Ratio.eq.{ratio}over64"
    elif name in {"12.6.4","8.8.4"}:
        size = f"size{name}"
        symmetry_opt = name
        structure = f"{name}_Tiling_Patterns"
    else:
        raise SystemExit("Unknown name, abort!")
    myfiles_path = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/myfiles")
    oosl_c_file = myfiles_path / "Optimization_of_Space_Length.c"
    base_path = Path(
        f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/H_Shaped_AC_B_CA/chi_ab_dp_chi_ac_dp_chi_bc_dp.eq.50.0_75.0_50.0/Proportion.eq.4over6/FaiA_FaiB_FaiC.eq.{(1-fb)*2/5:0.3f}_{fb:0.3f}_{(1-fb)*3/5:0.3f}/Ns.eq.1000_RK2_Method/")
    work_path = base_path / f"{structure}"
    optimization_path = work_path / f"Optimization_{symmetry_opt}_Symmetry"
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
        source_file = work_path / f"{size}_eq_{i/100:.2f}Rg/RK2_SCFT_Calculations/fc_zwei.dat"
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
    cmd_oosl = "gcc -lm -o kcao Optimization_of_Space_Length.c && ./kcao"
    kcao.command_run(cmd_oosl, oosl_path)
    # ----------------print-----------------
    time.sleep(1)
    size_file = oosl_path / "size_and_free_energy.dat"
    for line in size_file.read_text(encoding="utf-8").splitlines():
        print(line)

def main():
    name = "KP_II"#SCSplusC,KP_I,KP_II, 8.8.4_2
    fb = 0.54
    if name == "SCSplusC":
        cvd = 0
    elif name == "KP_I":
        cvd = 2
    else:
        cvd = 1
    # 0 for optimalisatie;1 for optimization; 2 for #optimierung
    mode = 2
    ratio = 60
    signal = 1
    min_size = 542
    number = 10
    if mode == 0:  # optimalisatie
        if number == 10:
            start = min_size - 4
            end = min_size + 6
        elif number == 11:
            start = min_size - 5
            end = min_size + 6
        else:
            start = 274
            end = 280
        for i in range(start, end):
            logging.info(f"name={name}, fb={fb}, i={i}, cvd={cvd}, mode={mode}")
            rk2_path = rk2_compute(name, i, cvd, ratio, signal, fb)
            time.sleep(3)
            difference_rhoc = rk2_path / "difference_rhoc.dat"
            lines = difference_rhoc.read_text().splitlines()
            rhoc_value = float(lines[-1].split()[1].strip())
            if rhoc_value > 1E-9:
                logging.warning(f"rhoc_value {rhoc_value} > 1E-9!!!!!!")
                break
            fc_zwei = rk2_path / "fc_zwei.dat"
            fc_zwei_lines = fc_zwei.read_text().splitlines()
            if len(str(i)) == 3:
                logging.info(f"{i/100:.2f}    {fc_zwei_lines[-1]}")
            elif len(str(i)) == 2:
                logging.info(f"{i/10:.1f}    {fc_zwei_lines[-1]}")
            else:
                raise SystemExit("Unknown number, abort!")
    elif mode == 1:  # optimization
        optimization(name, min_size, number, ratio, fb)
    elif mode == 2:#optimierung
        i = 0  # i=0:optimierung;
        rk2_path = rk2_compute(name, i, cvd, ratio, signal, fb)
        time.sleep(3)
        difference_rhoc = rk2_path / "difference_rhoc.dat"
        lines = difference_rhoc.read_text().splitlines()
        rhoc_value = float(lines[-1].split()[1].strip())
        if rhoc_value > 1E-9:
            logging.warning(f"rhoc_value {rhoc_value} > 1E-9!!!!!!")
        fc_zwei = rk2_path / "fc_zwei.dat"
        fc_zwei_lines = fc_zwei.read_text().splitlines()
        opt_energy = fc_zwei_lines[-1].split()[1].strip()
        logging.info(f"opt_energy = {opt_energy}")

if __name__ == "__main__":
    main()
