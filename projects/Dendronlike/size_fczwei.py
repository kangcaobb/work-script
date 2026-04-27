from pathlib import Path
#
def main():
    #----------------------------parameters---------------------------------
    start = 381
    end = 390
    tau = 1226
    #----------------------------path------------------------------
    work_path = Path(
        f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{tau}over2336_P_INIT/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.4096_RK2_Method")
    #-------------------------path with i------------------------------
    for i in range(start, end):
        if len(str(i)) == 2:
            target_path = work_path / f"Optimalisatie_P_Im3m_Symmetry"
            target_file = target_path / f"sizeIm3m.eq.{i / 10:.1f}Rg/RK2_SCFT_Calculations/fc_zwei.dat"
            data_1 = f"{i / 10:.1f}"
        elif len(str(i)) == 3:
            target_path = work_path
            target_file = target_path / f"sizeIm3m.eq.{i / 100:.2f}Rg/RK2_SCFT_Calculations/fc_zwei.dat"
            data_1 = f"{i / 100:.2f}"
        else:
            raise SystemExit("Unknown target_path, abort!")
        data_path = target_path / "fc_zwei_data.dat"
        # -------------------------------get_fczwei----------------------------------------------------
        if not Path(target_file).is_file():
            print(f"File {target_file} not found, skipping")
            continue
        lines = Path(target_file).read_text(encoding="utf-8").splitlines(keepends=True)
        if not lines:
            raise ValueError(f"file {target_file} is empty")
        lastline = lines[-1]
        data = f"{data_1} {lastline}"
        Path(data_path).open("a", encoding="utf-8").write(data)
    print("ALL DONE!")
    for line in Path(data_path).read_text(encoding="utf-8").splitlines():
        print(line)

if __name__ == "__main__":
    main()