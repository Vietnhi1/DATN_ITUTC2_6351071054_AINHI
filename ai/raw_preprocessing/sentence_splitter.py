# =========================================================
# FILE: sentence_splitter.py
# =========================================================

import re
import pandas as pd


# =========================================================
# HÀM TÁCH CÂU
# =========================================================
def split_sentences(text):

    sentences = re.split(

        r"[.,]| nhưng | và ",

        text
    )

    sentences = [

        s.strip()

        for s in sentences

        if len(s.strip()) > 5
    ]

    return sentences


# =========================================================
# MAIN
# =========================================================
def main():

    # Đọc file cleaned raw reviews
    df = pd.read_csv(
        "data/intermediate/cleaned_raw_reviews.csv"
    )

    rows = []

    stt = 1


    # =====================================================
    # DUYỆT TỪNG REVIEW
    # =====================================================
    for _, row in df.iterrows():

        review = str(row["cleaned_review"])

        rating = row["Rating"]

        # Tách câu
        sentences = split_sentences(review)


        # =================================================
        # LƯU TỪNG CÂU
        # =================================================
        for sentence in sentences:

            rows.append({

                "STT": stt,

                "rating": rating,

                "sentence": sentence
            })

            stt += 1


    # =====================================================
    # TẠO DATAFRAME
    # =====================================================
    df_sentences = pd.DataFrame(rows)


    # =====================================================
    # XÓA DUPLICATE
    # =====================================================
    df_sentences.drop_duplicates(

        subset=["sentence"],

        inplace=True
    )


    # =====================================================
    # LƯU FILE
    # =====================================================
    df_sentences.to_csv(

        "data/intermediate/split_sentences.csv",

        index=False,

        encoding="utf-8-sig"
    )


    print("===================================")
    print("Sentence splitting completed!")
    print("===================================")


# =========================================================
# ENTRY POINT
# =========================================================
if __name__ == "__main__":

    main()