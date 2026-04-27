import parent_pkg.my_function as kcao
from pathlib import Path
import time
import logging
#
kcao.setup_logger()
#-------------------------def---------------------------
def modify_file(file_path, dirname, fb, i, chi, signal):
    file_path = Path(file_path)
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        if dirname == "DG":
            lines[78] = f" nblok=108;"
            lines[82] = f" nthread=128;"
            lines[84] = f" ngrid_x=48;"
            lines[86] = f" ngrid_y=48;"
            lines[88] = f" ngrid_z=48;"
            lines[112] = f" space_length_y=space_length_x;"
            lines[114] = f" space_length_z=space_length_x;"
        elif dirname == "hex":
            lines[78] = f" nblok=28;"
            lines[82] = f" nthread=32;"
            lines[84] = f" ngrid_x=64;"
            lines[86] = f" ngrid_y=112;"
            lines[88] = f" ngrid_z=4;"
            lines[112] = f" space_length_y=sqrt(3.0)*space_length_x;"
            lines[114] = f" space_length_z=((double)(ngrid_z)/(double)(ngrid_x))*space_length_x;"
        elif dirname == "LAM":
            lines[78] = f" nblok=4;"
            lines[82] = f" nthread=4;"
            lines[84] = f" ngrid_x=32;"
            lines[86] = f" ngrid_y=32;"
            lines[88] = f" ngrid_z=4;"
            lines[112] = f" space_length_y=space_length_x;"
            lines[114] = f" space_length_z=((double)(ngrid_z)/(double)(ngrid_x))*space_length_x;"
        else:
            raise SystemExit("Unknown dirname, abort!")
        #-------------chain_length-----------
        lines[90] = f" chain_length_a={600-6*fb};"
        lines[92] = f" chain_length_b={20*fb};"
        lines[94] = f" chain_length_c={400-4*fb};"
        #----------------signal----------------------
        lines[98] = f" signal={signal};"
        # -------------space_length-----------
        lines[110] = f" space_length_x={i};"
        #-------------chi---------
        lines[130] = f" chi_ab_dp={chi:.1f};"
        lines[132] = f" chi_ac_dp={chi:.1f};"
        lines[134] = f" chi_bc_dp={chi:.1f};"
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----{i}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")
    except Exception as e:
        logging.error(f"Unexpected error: {e}", exc_info=True)
#-------------------------path---------------------------------------

def main():
    # ----------------------------parameters---------------------------------
    dirname = "DG" # LAM, hex, DG
    cvd = 0
    fb = 51
    chi = 36
    fb_2 = fb - 1 #Anfangs Fields from here
    chi_2 = chi  # Anfangs Fields from here
    signal = 1  # 0:只读密度;1：密度和场
    network = "B" #哪个组分形成网络
    #---------------------------main_path-----------------------------
    if dirname == "hex":
        symmetry = f"hex_{network}_p6mm"
        symmetry_opt = "hex_p6mm"
        n_rk2 = 32
    elif dirname == "DG":
        symmetry = f"D3F_{network}_Ia3d"
        symmetry_opt = "D3F_Ia3d"
        n_rk2 = 128
    elif dirname == "LAM":
        symmetry = "LAM"
        symmetry_opt = "LAM"
        n_rk2 = 4
    else:
        symmetry = "UNKNOWN"
        symmetry_opt = "UNKNOWN"
        n_rk2 = "UNKNOWN"
    if symmetry == "UNKNOWN":
        raise SystemExit("Unknown symmetry, abort!")
    base_path = Path(
        f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/H_Shaped_AC_B_CA/chi_ab_ac_bc_dp.eq.{chi:.1f}/Proportion.eq.6over4/FaiA_FaiB_FaiC.eq.0.{600 - 6 * fb}_0.{fb}0_0.{400 - 4 * fb}/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.2000_RK2_Method/{symmetry}_Symmetry")
    logging.info(f"Base path:\n{base_path}")
    Optimierung_path = base_path / f"Optimierung_{symmetry_opt}_Symmetry"
    Optimization_path = base_path / f"Optimization_{symmetry_opt}_Symmetry"
    #---------------------------get opt size------------------
    i = None
    opt_size_file = Optimization_path / "Optimization_of_Space_Length/size_and_free_energy.dat"
    lines = Path(opt_size_file).read_text(encoding="utf-8").splitlines()
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("size="):
            i = float(line.split("=", 1)[1].strip())
            break
    #------------------------------------fop----------------------------------
    fop_path = Optimierung_path / "Fabrication_of_Parameters_for_RK2_SCFT_Calculations"
    fop_file = Path(
        "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/myfiles/H_shape/Fabrication_of_Parameters_for_RK2_SCFT_Calculations.c")
    kcao.file_copy(fop_file, fop_path)
    target_fop_file = fop_path / "Fabrication_of_Parameters_for_RK2_SCFT_Calculations.c"
    modify_file(target_fop_file, dirname, fb, i, chi, signal)
    cmd_fop = "gcc -lm -o kcao Fabrication_of_Parameters_for_RK2_SCFT_Calculations.c && ./kcao"
    kcao.execute_command(cmd_fop, fop_path)
    time.sleep(1)
    #--------------------------------------rk2-----------------------------
    rk2_path = Optimierung_path / "RK2_SCFT_Calculations"
    AC_B_CA_SCFT_RK2 = Path(
        f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/H_Shaped_AC_B_CA/Computer_Codes/00_Initial_Equilibrium_Mesophase/Pseudo_Spectral_Method/RK2_{n_rk2:03d}/AC_B_CA_SCFT_RK2_{n_rk2:03d}")
    if signal == 1:
        Anfangs_path = Path(
            f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/H_Shaped_AC_B_CA/chi_ab_ac_bc_dp.eq.{chi_2:.1f}/Proportion.eq.6over4/FaiA_FaiB_FaiC.eq.0.{600 - 6 * fb_2}_0.{fb_2}0_0.{400 - 4 * fb_2}/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.2000_RK2_Method/{symmetry}_Symmetry/Optimierung_{symmetry_opt}_Symmetry/RK2_SCFT_Calculations")
        Anfangs_files = [
            ("final_density_field_a.dat", "Anfangs_Density_Field_a.dat"),
            ("final_density_field_b.dat", "Anfangs_Density_Field_b.dat"),
            ("final_density_field_c.dat", "Anfangs_Density_Field_c.dat"),
            ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
            ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat"),
            ("final_fluctuating_field_c.dat", "Anfangs_Fluctuating_Field_c.dat")
        ]
        kcao.rename_copy(Anfangs_path, rk2_path, Anfangs_files)
    elif signal == 0:
        Anfangs_path = base_path / "Fabrication_of_Initial_Density_Fields"
        Anfangs_files = [
            "Anfangs_Density_Field_a.dat",
            "Anfangs_Density_Field_b.dat",
            "Anfangs_Density_Field_c.dat"
        ]
        kcao.copy_list_files(Anfangs_path, rk2_path, Anfangs_files)
    else:
        raise SystemExit("Unknown signal, abort!")
    para_files = ["Integer_Parameters.dat", "Real_Parameters.dat"]
    kcao.copy_list_files(fop_path, rk2_path, para_files)
    kcao.file_copy(AC_B_CA_SCFT_RK2, rk2_path)
    cmd_rk2 = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./AC_B_CA_SCFT_RK2_{n_rk2:03d} &"
    kcao.execute_command(cmd_rk2, rk2_path)

if __name__ == "__main__":
    main()
