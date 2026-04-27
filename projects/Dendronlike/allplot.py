import os
import time
import shutil

def create_folder(target_ptah):
    if not os.path.exists(target_ptah):
        os.makedirs(target_ptah)

def file_copy(source_file, target_dir, i, j, chi):
    target_file = os.path.join(target_dir, f"i{i}-j{j:04d}.dat")
    shutil.copy2(source_file, target_file)
    print(f"copied -----i={i}-j={j:04d}, chi={chi}")

def main():
    i = 3072
    for chi in range(161, 162):
        all_j = [1504]
        if chi == 166:
            all_j.extend([1488, 1440])
        elif chi == 167:
            all_j.extend([1488, 1440])
        elif chi == 168:
            all_j.extend([1488, 2528, 3168])
        elif chi == 169:
            all_j.extend([1488])
        for j in all_j:
            if j == i:
                continue
            if i > j > 7 * i // 12:
                abc = "C1A1A2A4A8B16"
            elif j == 7 * i // 12:
                abc = "C1A2A4A8B16"
            elif 7 * i // 12 > j > i // 2:
                abc = "C1C2A2A4A8B16"
            elif j == i // 2:
                abc = "C1C2A4A8B16"
            elif i // 2 > j > i // 3:
                abc = "C1C2C4A4A8B16"
            elif j == i // 3:
                abc = "C1C2C4A8B16"
            elif i // 3 > j > 0:
                abc = "C1C2C4C8A8B16"
            elif j > i:
                abc = "A1A2A4A8B16C16"
            else:
                raise ValueError(f"error in i = {i}, j = {j}")
            plot_path = f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.{chi}.0/04_Prediction_of_SCFT_Calculations/number_of_basis_functions.eq.502/FaiA.eq.{j:04d}over4096_{abc}/Plot"
            plot_path = f"/home/kcao/桌面/1/chi_ab_dp.eq.{chi}.0/FaiA.eq.{j:04d}over4096_{abc}/Plot/"
            initial_file = os.path.join(plot_path, "initial_density_fields_plot.dat")
            allplot_path = f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.160.0/04_Prediction_of_SCFT_Calculations/number_of_basis_functions.eq.502/allplot/{abc}_{i}"
            home_plot_path = f"/home/kcao/桌面/dendronlike_plot/{i}/chi_ab_dp.eq.{chi}.0/{abc}_{i}"
            #
            if not os.path.exists(initial_file):
                # print(f"no initial_density_fields_plot.dat---------i={i}-j={j:04d}")
                continue
            create_folder(allplot_path)
            create_folder(home_plot_path)
            file_copy(initial_file, allplot_path, i, j, chi)
            file_copy(initial_file, home_plot_path, i, j, chi)
            time.sleep(1)
    print("all done!")

if __name__ == "__main__":
    main()
