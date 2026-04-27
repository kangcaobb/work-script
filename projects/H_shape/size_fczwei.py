from pathlib import Path

#
def main():
    #----------------------------parameters---------------------------------
    dirname = "DG" # LAM, hex, DG
    start = 585
    end = 600
    fb = 50
    chi = 36
    network = "AC"  # 哪个组分形成网络
    #----------------------------path------------------------------
    if dirname == "hex":
        symmetry = f"hex_{network}_p6mm"
        symmetry_opt = "hex_p6mm"
        size_name = "p6mm"
    elif dirname == "DG":
        symmetry = f"D3F_{network}_Ia3d"
        symmetry_opt = "D3F_Ia3d"
        size_name = "Ia3d"
    elif dirname == "LAM":
        symmetry = "LAM"
        symmetry_opt = "LAM"
        size_name = "LAM"
    else:
        symmetry = "UNKNOWN"
        symmetry_opt = "UNKNOWN"
        size_name = "UNKNOWN"
    if symmetry == "UNKNOWN":
        raise SystemExit("Unknown dirname, abort!")
    base_path = Path(
        f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/H_Shaped_AC_B_CA/chi_ab_ac_bc_dp.eq.{chi:.1f}/Proportion.eq.6over4/FaiA_FaiB_FaiC.eq.0.{600 - 6 * fb}_0.{fb}0_0.{400 - 4 * fb}/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.2000_RK2_Method/{symmetry}_Symmetry")
        #-------------------------path with i------------------------------
    for i in range(start, end):
        if len(str(i)) == 2:
            target_path = base_path / f"Optimalisatie_{symmetry_opt}_Symmetry"
            target_file = target_path / f"size{size_name}.eq.{i / 10:.1f}Rg/RK2_SCFT_Calculations/fc_zwei.dat"
            data_1 = f"{i / 10:.1f}"
        elif len(str(i)) == 3:
            target_path = base_path
            target_file = target_path / f"size{size_name}.eq.{i / 100:.2f}Rg/RK2_SCFT_Calculations/fc_zwei.dat"
            data_1 = f"{i / 100:.2f}"
        else:
            target_path = "UNKNOWN"
            target_file = "UNKNOWN"
            data_1 = "UNKNOWN"
        if target_path == "UNKNOWN":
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

if __name__ == "__main__":
    main()
