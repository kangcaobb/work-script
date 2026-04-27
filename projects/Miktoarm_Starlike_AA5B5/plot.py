import parent_pkg.my_function as kcao
from pathlib import Path

def main() -> None:
    for fa in range(63, 64):
        #---------------------
        chi_path = Path("/home/kcao/6T_1/Microphase_Separation/Miktoarm_Starlike_AA5B5/chi_ab_dp.eq.60.0")
        base_path = chi_path / f"FaiA.eq.0.{fa}/Tau.eq.0.510/A15_A_Pm3n_Symmetry/number_of_basis_functions.eq.501"
        optimierung_path = base_path / f"Optimierung_of_A15_Pm3n_Symmetry"
        plot_path = optimierung_path / "plot"
        f90_file = Path("/home/kcao/6T_1/Microphase_Separation/Miktoarm_Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.0.33/Tau.eq.0.510/A15_A_Pm3n_Symmetry/number_of_basis_functions.eq.501/Optimierung_of_A15_Pm3n_Symmetry/plot/kcao")
        final_files_path = optimierung_path / "BI_Spectral_SCFT_Calculations"
        final_files = [
            "final_density_field_a.dat",
            "final_density_field_b.dat",
            "final_fluctuating_field_a.dat",
            "final_fluctuating_field_b.dat"
        ]
        #-----------------------
        kcao.file_copy(f90_file, plot_path)
        kcao.copy_list_files(final_files_path, plot_path, final_files)
        cmd = "chmod +x kcao && nohup ./kcao&"
        kcao.command_run(cmd, plot_path)

if __name__ == "__main__":
    main()
