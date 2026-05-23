# =========================================================
# FILE: clean_data.py
#
# Mục đích:
# Làm sạch dataset đã gán nhãn
# =========================================================


# =========================================================
# IMPORT
# =========================================================
import pandas as pd

from preprocess import clean_text



# =========================================================
# MAIN
# =========================================================
def main():

    # =====================================================
    # ĐỌC FILE LABELED DATA
    # =====================================================
    df = pd.read_csv(

        r"D:\cosmetic_sentiment_project\data\labeled\labeled_reviews.csv",

        encoding="utf-8",

        encoding_errors="ignore",
        on_bad_lines="skip"
    )



    # =====================================================
    # CLEAN SENTENCE
    # =====================================================
    df["clean_sentence"] = (

        df["sentence"]

        .astype(str)

        .apply(clean_text)
    )



    # =====================================================
    # XÓA DUPLICATE
    # =====================================================
    df.drop_duplicates(

        subset=["clean_sentence"],

        inplace=True
    )



    # =====================================================
    # XÓA NULL
    # =====================================================
    df.dropna(

        subset=["clean_sentence"],

        inplace=True
    )



    # =====================================================
    # XÓA CÂU QUÁ NGẮN
    # =====================================================
    df = df[
        df["clean_sentence"]
        .str.split()
        .str.len() >= 3
    ]



    # =====================================================
    # RESET INDEX
    # =====================================================
    df.reset_index(

        drop=True,

        inplace=True
    )



    # =====================================================
    # LƯU FILE
    # =====================================================
    output_path = (

        r"D:\cosmetic_sentiment_project\data\processed"
        r"\cleaned_reviews.csv"
    )

    df.to_csv(

        output_path,

        index=False,

        encoding="utf-8-sig"
    )



    print("===================================")
    print("Cleaned reviews created successfully!")
    print("Saved:")
    print(output_path)
    print("===================================")



# =========================================================
# ENTRY POINT
# =========================================================
if __name__ == "__main__":

    main()