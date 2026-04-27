import parent_pkg.my_function as kcao
from pathlib import Path
import time
import logging
#-------------------logging----------------
log_path = Path(__file__).with_suffix('.log')
kcao.setup_logger()
#-----------------------def---------------------
def modify_file(file_path, phase, tau, i, signal):
    file_path = Path(file_path)
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        if phase == "DP":
            lines[74] = f" nblok=32;"
            lines[78] = f" nthread=32;"
            lines[80] = f" ngrid_x=32;"
            lines[82] = f" ngrid_y=32;"
            lines[84] = f" ngrid_z=32;"
        elif phase == "hex":
            lines[74] = f" nblok=7;"
            lines[78] = f" nthread=8;"
            lines[80] = f" ngrid_x=32;"
            lines[82] = f" ngrid_y=56;"
            lines[84] = f" ngrid_z=4;"
            lines[110] = f" space_length_y=sqrt(3.0)*space_length_x;"
            lines[112] = f" space_length_z=((double)(ngrid_z)/(double)(ngrid_x))*space_length_x;"
        elif phase == "FKN":
            lines[74] = f" nblok=256;"
            lines[78] = f" nthread=256;"
            lines[80] = f" ngrid_x=64;"
            lines[82] = f" ngrid_y=64;"
            lines[84] = f" ngrid_z=64;"
        else:
            raise Exception(f"Unknown phase {phase}")
        lines[86] = f" e1bt_chain_length_a={tau};"
        lines[88] = f" z2bt_chain_length_a={(2336 - tau) // 5};"
        lines[96] = f" signal={signal};"
        if len(str(i)) == 2:
            lines[108] = f" space_length_x={i/10:.1f};"
        elif len(str(i)) == 3:
            lines[108] = f" space_length_x={i/100:.2f};"
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----{i}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")
    except Exception as e:
        logging.error(f"Unexpected error: {e}", exc_info=True)
#----------------------------------------
def sub_main(phase, tau, i, signal, cvd, tau_2):
    #----------------------path---------------------
    if phase == "DP":
        work_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{tau}over2336_P_INIT/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.4096_RK2_Method")
        symmetry = "P_Im3m_Symmetry"
        size = "Im3m"
        nthread = 32
    elif phase == "hex":
        work_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Phase_Boundaries/Transition_Point_from_hex_Mesophase_to_P_Mesophase/Ns.eq.4096_RK2_Method/hex_Mesophase/Tau.eq.{tau}over2336")
        symmetry = "hex_p6mm_Symmetry"
        size = "p6mm"
        nthread = 8
    elif phase == "FKN":
        work_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Phase_Boundaries/Transition_Point_from_P_Mesophase_to_FKN_Mesophase/Ns.eq.4096_RK2_Method/FKN_Mesophase/Tau.eq.{tau}over2336")
        symmetry = "FKN_Pm3n_Symmetry"
        size = "Pm3n"
        nthread = 256
    else:
        raise ValueError(f"Unknown phase {phase}")
    logging.info(f"work_path:\n{work_path}")
    if len(str(i)) == 2:
        target_path = work_path / f"Optimalisatie_{symmetry}/grootte{size}.eq.{i/10:.1f}Rg"
    elif len(str(i)) == 3:
        target_path = work_path / f"size{size}.eq.{i/100:.2f}Rg"
    else:
        raise ValueError(f"error i ------i={i}")
    logging.info(f"target path:\n{target_path}")
    #----------------------fop_path-------------------
    fop_file = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/public_files/Fabrication_of_Parameters_for_RK2_SCFT_Calculations.c")
    fop_path = target_path / "Fabrication_of_Parameters_for_RK2_SCFT_Calculations"
    kcao.file_copy(fop_file, fop_path)
    target_fop_file = fop_path / "Fabrication_of_Parameters_for_RK2_SCFT_Calculations.c"
    modify_file(target_fop_file, phase, tau, i, signal)
    cmd_fop = "gcc -lm -o kcao Fabrication_of_Parameters_for_RK2_SCFT_Calculations.c && ./kcao"
    kcao.command_run(cmd_fop, fop_path)
    time.sleep(1)
    #-----------------RK2_SCFT_Calculations--------------
    rk2_path = target_path / "RK2_SCFT_Calculations"
    rk2_program = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/Computer_Codes/00_Initial_Equilibrium_Mesophase/Pseudo_Spectral_Method/RK2_{nthread:03d}/AAmBm_SCFT_RK2_{nthread:03d}")
    if signal == 1:
        if phase == "DP":
            anfangs_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{tau_2}over2336_P_INIT/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.4096_RK2_Method/Optimierung_P_Im3m_Symmetry/RK2_SCFT_Calculations")
        elif phase == "hex":
            anfangs_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Phase_Boundaries/Transition_Point_from_hex_Mesophase_to_P_Mesophase/Ns.eq.4096_RK2_Method/hex_Mesophase/Tau.eq.{tau_2}over2336/Optimierung_hex_p6mm_Symmetry/RK2_SCFT_Calculations/")
        elif phase == "FKN":
            anfangs_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Phase_Boundaries/Transition_Point_from_P_Mesophase_to_FKN_Mesophase/Ns.eq.4096_RK2_Method/FKN_Mesophase/Tau.eq.1141over2336/sizePm3n.eq.5.42Rg/RK2_SCFT_Calculations/")
        else:
            raise ValueError(f"Unknown phase {phase}")
        anfangs_files = [
            ("final_density_field_a.dat", "Anfangs_Density_Field_a.dat"),
            ("final_density_field_b.dat", "Anfangs_Density_Field_b.dat"),
            ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
            ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat")
        ]
        kcao.rename_copy(anfangs_path, rk2_path, anfangs_files)
    elif signal == 0:
        if phase == "DP":
            anfangs_path = work_path / "Fabrication_of_Initial_Guess"
        elif phase == "hex":
            anfangs_path = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Phase_Boundaries/Transition_Point_from_hex_Mesophase_to_P_Mesophase/Ns.eq.4096_RK2_Method/hex_Mesophase/Tau.eq.1251over2336/Optimalisatie_hex_p6mm_Symmetry_02/Fabrication_of_Initial_Density_Fields/")
        elif phase == "FKN":
            anfangs_path = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Phase_Boundaries/Transition_Point_from_P_Mesophase_to_FKN_Mesophase/Ns.eq.4096_RK2_Method/FKN_Mesophase/Fabrication_of_Initial_Density_Fields/")
        else:
            raise ValueError(f"Unknown phase {phase}")
        anfangs_files = [
            "Anfangs_Density_Field_a.dat",
            "Anfangs_Density_Field_b.dat"
        ]
        kcao.copy_list_files(anfangs_path, rk2_path, anfangs_files)
    else:
        raise SystemExit("Unknown signal, abort!")
    para_files = ["Integer_Parameters.dat", "Real_Parameters.dat"]
    kcao.copy_list_files(fop_path, rk2_path, para_files)
    kcao.file_copy(rk2_program, rk2_path)
    cmd_rk2 = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./AAmBm_SCFT_RK2_{nthread:03d} &"
    kcao.command_popen(cmd_rk2, rk2_path)

def main():
    phase = "FKN"
    tau = 1141
    signal = 1
    i = 539
    cvd = 0
    tau_2 = tau - 5
    sub_main(phase, tau, i, signal, cvd, tau_2)

if __name__ == "__main__":
    main()