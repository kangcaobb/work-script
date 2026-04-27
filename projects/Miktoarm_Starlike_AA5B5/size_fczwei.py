from pathlib import Path
#
def main():
    #----------------------------parameters---------------------------------
    fa = 63
    start = 545
    end = 550
    #----------------------------path------------------------------
    chi_path = Path("/home/kcao/6T_1/Microphase_Separation/Miktoarm_Starlike_AA5B5/chi_ab_dp.eq.60.0")
    work_path = chi_path / f"FaiA.eq.0.{fa}/Tau.eq.0.510/A15_A_Pm3n_Symmetry/number_of_basis_functions.eq.501"
    #-------------------------path with i------------------------------
    for i in range(start, end+1):
        target_path = work_path / f"GroessePm3n.eq.{i/100:.2f}Rg"
        target_file = target_path / "BI_Spectral_SCFT_Calculations/fc_zwei.dat"
        data_1 = f"{i / 100:.2f}"
        # -------------------------------get_fczwei----------------------------------------------------
        if not Path(target_file).is_file():
            print(f"File {target_file} not found, skipping")
            continue
        lines = Path(target_file).read_text(encoding="utf-8").splitlines(keepends=True)
        if not lines:
            raise ValueError(f"file {target_file} is empty")
        lastline = lines[-1].strip()
        data = f"{data_1} {lastline}"
        print(f"{data}")
    print("ALL DONE!")

if __name__ == "__main__":
    main()