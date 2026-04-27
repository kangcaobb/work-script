from pathlib import Path

def main() -> None:
    i = 3072
    for j in range(3232, 848-1, -16):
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
        work_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.160.0/04_Prediction_of_SCFT_Calculations/number_of_basis_functions.eq.502/FaiA.eq.{j:04d}over4096_{abc}/PI_Spectral_SCFT_Calculations/")
        fc_zwei_dat = work_path / "fc_zwei.dat"
        if not fc_zwei_dat.is_file():
            print(f"file not found in i={i}, j={j}")
            continue
        lines = fc_zwei_dat.read_text(encoding="utf-8").splitlines()
        last_line = lines[-1].strip().split()[1]
        with open("/home/kcao/桌面/fc_zwei_all.dat", "a") as f:
            f.write(f"{j}\t{last_line}\n")
    print("ALL DONE!")


if __name__ == "__main__":
    main()
