import os
import time
import shutil

def create_folder(target_ptah):
    if not os.path.exists(target_ptah):
        os.makedirs(target_ptah)

def file_copy(source_file, target_dir, i, j):
    target_file = os.path.join(target_dir, f"i{i}-j{j:04d}.dat")
    shutil.copy2(source_file, target_file)
    print(f"copied -----i={i}-j={j:04d}")

def main():
    i = 1166
    abc = "CCmAmBm"
    start = 1095
    end = 1095 - 1
    for fa in range(start, end, -15):
        j = fa
        type_path = f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/04_Prediction_of_SCFT_Calculations/number_of_basis_functions.eq.502/02_Type_Zwei/"
        plot_path = os.path.join(type_path, f"FaiA.eq.{fa:04d}over4096_{abc}/Plot")
        initial_file = os.path.join(plot_path, "initial_density_fields_plot.dat")
        allplot_path = f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.1166over2336_P_INIT/04_Prediction_of_SCFT_Calculations/number_of_basis_functions.eq.502/02_Type_Zwei/allplot/{abc}_{i}"
        home_plot_path = f"/home/kcao/桌面/starlike_plot/{abc}_{i}"
        create_folder(allplot_path)
        create_folder(home_plot_path)
        #
        if not os.path.exists(initial_file):
            print(f"no initial_density_fields_plot.dat---------i={i}-j={j:04d}, fa={fa}")
            continue
        file_copy(initial_file, allplot_path, i, j)
        file_copy(initial_file, home_plot_path, i, j)
        time.sleep(1)
    print("all done!")

if __name__ == "__main__":
    main()
