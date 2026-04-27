import parent_pkg.my_function as kcao
from pathlib import Path
import time
import logging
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
        #----------------chain_length_a---------------
        lines[90] = f" chain_length_a={600-6*fb};"
        lines[92] = f" chain_length_b={20*fb};"
        lines[94] = f" chain_length_c={400-4*fb};"
        #----------------signal----------------------
        lines[98] = f" signal={signal};"
        #-------------space_length-----------
        if len(str(i)) == 2:
            lines[110] = f" space_length_x={i/10:.1f};"
        elif len(str(i)) == 3:
            lines[110] = f" space_length_x={i/100:.2f};"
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
#
log_path = Path(__file__).with_suffix('.log')
kcao.setup_logger()
#-----------------------------------------------
def main():
    #----------------------------parameters---------------------------------
    dirname = "DG"  # LAM, hex, DG
    i = 607
    cvd = 0
    fb = 51 #B组分的体积分数%
    chi = 36
    fb_2 = fb - 1 #Anfangs Fields from here, +1 减少的算; -1 增大的算
    chi_2 = chi #Anfangs Fields from here
    signal = 1 #0:只读密度;1：密度和场
    network = "B" #哪个组分形成网络
    #---------------------------main_path-----------------------------
    if dirname == "hex":
        symmetry = f"hex_{network}_p6mm"
        symmetry_opt = "hex_p6mm"
        size_name = "p6mm"
        n_rk2 = 32
    elif dirname == "DG":
        symmetry = f"D3F_{network}_Ia3d"
        symmetry_opt = "D3F_Ia3d"
        size_name = "Ia3d"
        n_rk2 = 128
    elif dirname == "LAM":
        symmetry = "LAM"
        symmetry_opt = "LAM"
        size_name = "LAM"
        n_rk2 = 4
    else:
        # 兜底，避免未定义
        symmetry = "UNKNOWN"
        symmetry_opt = "UNKNOWN"
        n_rk2 = "UNKNOWN"
        size_name = "UNKNOWN"
    if symmetry == "UNKNOWN":
        raise SystemExit("Unknown symmetry, abort!")
    base_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/H_Shaped_AC_B_CA/chi_ab_ac_bc_dp.eq.{chi:.1f}/Proportion.eq.6over4/FaiA_FaiB_FaiC.eq.0.{600-6*fb}_0.{fb}0_0.{400-4*fb}/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.2000_RK2_Method/{symmetry}_Symmetry")
    logging.info(f"Base path:\n{base_path}")
    if len(str(i)) == 2:
        target_path = base_path / f"Optimalisatie_{symmetry_opt}_Symmetry/size{size_name}.eq.{i/10:.1f}Rg"
    elif len(str(i)) == 3:
        target_path = base_path / f"size{size_name}.eq.{i/100:.2f}Rg"
    else:
        target_path = "UNKNOWN"
    logging.info(f"Target path:\n{target_path}")
    #------------------------------fop_path---------------------------------------------------
    fop_file = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/myfiles/H_shape/Fabrication_of_Parameters_for_RK2_SCFT_Calculations.c")
    fop_path = target_path / "Fabrication_of_Parameters_for_RK2_SCFT_Calculations"
    kcao.file_copy(fop_file, fop_path)
    target_fop_file = fop_path / "Fabrication_of_Parameters_for_RK2_SCFT_Calculations.c"
    modify_file(target_fop_file, dirname, fb, i, chi, signal)
    cmd_fop = "gcc -lm -o kcao Fabrication_of_Parameters_for_RK2_SCFT_Calculations.c && ./kcao"
    kcao.execute_command(cmd_fop, fop_path)
    time.sleep(1)
    #----------------------------rk2_path---------------------------------------------------------
    rk2_path = target_path / "RK2_SCFT_Calculations"
    AC_B_CA_SCFT_RK2 = Path(
        f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/H_Shaped_AC_B_CA/Computer_Codes/00_Initial_Equilibrium_Mesophase/Pseudo_Spectral_Method/RK2_{n_rk2:03d}/AC_B_CA_SCFT_RK2_{n_rk2:03d}")
    if signal == 1:
        Anfangs_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/H_Shaped_AC_B_CA/chi_ab_ac_bc_dp.eq.{chi_2:.1f}/Proportion.eq.6over4/FaiA_FaiB_FaiC.eq.0.{600-6*fb_2}_0.{fb_2}0_0.{400-4*fb_2}/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.2000_RK2_Method/{symmetry}_Symmetry/Optimierung_{symmetry_opt}_Symmetry/RK2_SCFT_Calculations")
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
    para_files = ["Integer_Parameters.dat","Real_Parameters.dat"]
    kcao.copy_list_files(fop_path, rk2_path, para_files)
    kcao.file_copy(AC_B_CA_SCFT_RK2, rk2_path)
    cmd_rk2 = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./AC_B_CA_SCFT_RK2_{n_rk2:03d} &"
    kcao.execute_command(cmd_rk2, rk2_path)

if __name__ == "__main__":
    main()