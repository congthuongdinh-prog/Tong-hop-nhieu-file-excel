from pathlib import P
import pandas as pd


def merge_excel_files(input_files: list[str], output_file: str) -> None:
    frames = []

    for file in input_files:
        df = pd.read_excel(file)
        df["Source_File"] = Path(file).name
        frames.append(df)

    merged_df = pd.concat(frames, ignore_index=True)
    merged_df.to_excel(output_file, index=False)


if __name__ == "__main__":
    files_to_merge = [
        "demo_file_1.xlsx",
        "demo_file_2.xlsx",
        "demo_file_3.xlsx",
    ]
    output_path = "tong_hop_du_lieu.xlsx"

    merge_excel_files(files_to_merge, output_path)
    print(f"Da tong hop xong! File ket qua: {output_path}")
