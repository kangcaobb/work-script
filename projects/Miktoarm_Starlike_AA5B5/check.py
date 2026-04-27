from pathlib import Path
#------------------------------
def read_file(file_path: Path) -> dict:
    file_dict = {}
    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()
            #跳过空行和注释行
            if not line or line.startswith("#"):
                    continue
            parts = line.split("=")
            name = parts[0].strip()
            content = parts[1].strip()
            file_dict[name] = content
    return file_dict
#-----------------def-----------------------
def main():
    # fa = 34
    # start = 453
    # end = 462
    # for space_length in range(start, end+1):
    #     chi_path = Path("/home/kcao/6T_1/Microphase_Separation/Miktoarm_Starlike_AA5B5/chi_ab_dp.eq.60.0")
    #     number_path = chi_path / f"FaiA.eq.0.{fa}/Tau.eq.0.510/A15_A_Pm3n_Symmetry/number_of_basis_functions.eq.501"
    #     groesse_path = number_path / f"GroessePm3n.eq.{space_length/100:.2f}Rg"
    #     rhoc_dat = groesse_path / "BI_Spectral_SCFT_Calculations/difference_rhoc.dat"
    #     for line in rhoc_dat.read_text().splitlines():
    #         psic_value = float(line.strip())
    #         if psic_value > 1E-13:
    #             print(f"psic_value {psic_value} exceeds 1E-13!!!!!!-------------fa=0.{fa},space_length={space_length/100:.2f}")
    #             break
    parameters_path = Path("/home/kcao/桌面/python_code/my_work/Miktoarm_Starlike_AA5B5/parameters.txt")
    file_dict = read_file(parameters_path)
    fa = int(file_dict.get("fa"))
    # folder_path = Path(f'/home/kcao/6T_1/Microphase_Separation/Miktoarm_Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.0.{fa}')
    folder_path = Path(f'/home/kcao/6T_1/Microphase_Separation/Miktoarm_Starlike_AA5B5/chi_ab_dp.eq.60.0')
    a = "no problem"
    for item in folder_path.rglob("*"):
        if item.is_file() and item.name == "difference_rhoc.dat":
            for line in item.read_text().splitlines():
                if len(line.strip().split()) == 2:
                    continue
                psic_value = float(line.strip())
                if psic_value > 1E-13:
                    a = "error!!!!!!!!!!!"
                    print(f"{item.parent}")
    print(f"{a}")

if __name__ == '__main__':
    main()