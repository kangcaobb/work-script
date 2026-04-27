from pathlib import Path
import logging

def main() -> None:
    i=3072
    for chi in range(160, 171):
        for j in range(848, 3232+1, 16):
            if j == i:#j == 7*i//12 or j == i//2 or j == i//3 or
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
            check_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.{chi}.0/03_Reverse_SCFT_Calculations/number_of_basis_functions.eq.502/FaiA.eq.{j:04d}over4096_{abc}/BI_Spectral_RSCFT_Calculations/")
            psic_dat = check_path / "difference_psicb.dat"
            if not psic_dat.is_file():
                logging.warning(f"file {psic_dat} not found")
                continue
            for line in psic_dat.read_text().splitlines():
                psic_value = float(line.strip())
                if psic_value > 1E-13:
                    logging.warning(f"psic_value {psic_value} > 1E-13 in i={i}, j={j}, chi={chi}")
    logging.info("ALL DONE!")

if __name__ == "__main__":
    main()
