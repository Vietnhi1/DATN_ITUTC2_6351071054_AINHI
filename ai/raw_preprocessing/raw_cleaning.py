# =========================================================
# FILE: ai/raw_preprocessing/raw_cleaning.py
#
# Mục đích:
# Làm sạch dữ liệu review thô crawl từ Shopee/Lazada
#
# OUTPUT:
# data/intermediate/cleaned_raw_reviews.csv
# =========================================================


# =========================================================
# IMPORT THƯ VIỆN
# =========================================================
import re
import pandas as pd



# =========================================================
# SLANG DICTIONARY
# =========================================================
slang_dict = {

    "sp": "sản phẩm",
    "ko": "không",
    "k": "không",
    "khong": "không",
    "mk": "mình",
    "mn": "mọi người",
    "ok": "tốt",
    "rat": "rất",
    "tot": "tốt",
    "dep": "đẹp",
    "mui": "mùi",
    "hoi": "hơi",
    "dc": "được",
    "dung": "dùng",
    "vs": "với",
    "nhe": "nhé"

}



# =========================================================
# CHUẨN HÓA SLANG
# =========================================================
def normalize_slang(text):

    words = text.split()

    normalized_words = []

    for word in words:

        normalized_words.append(
            slang_dict.get(word, word)
        )

    return " ".join(normalized_words)



# =========================================================
# XÓA USERNAME
# =========================================================
def remove_username(text):

    return re.sub(
        r"\b\w*\*+\w*\b",
        "",
        text
    )



# =========================================================
# XÓA LINK
# =========================================================
def remove_links(text):

    return re.sub(
        r"http\S+|www\S+",
        "",
        text
    )



# =========================================================
# XÓA SỐ ĐIỆN THOẠI
# =========================================================
def remove_phone_numbers(text):

    return re.sub(
        r"\d{9,11}",
        "",
        text
    )



# =========================================================
# XÓA EMOJI
# =========================================================
def remove_emoji(text):

    emoji_pattern = re.compile(
        "["
        u"\U0001F600-\U0001F64F"
        u"\U0001F300-\U0001F5FF"
        u"\U0001F680-\U0001F6FF"
        u"\U0001F1E0-\U0001F1FF"
        "]+",
        flags=re.UNICODE
    )

    return emoji_pattern.sub(r'', text)



# =========================================================
# XÓA KÝ TỰ ĐẶC BIỆT
#
# Giữ:
# - chữ tiếng Việt
# - số
# - dấu chấm
# - dấu phẩy
# =========================================================
def remove_special_characters(text):

    return re.sub(
        r"[^a-zA-ZÀ-ỹ0-9\s.,]",
        " ",
        text
    )



# =========================================================
# XÓA TEXT UI SHOPEE
# =========================================================
def remove_shopee_ui_text(text):

    text = re.sub(
        r"hữu ích\??",
        "",
        text
    )

    text = re.sub(
        r"phản hồi của người bán.*",
        "",
        text
    )

    return text



# =========================================================
# XÓA NỘI DUNG KHÔNG LIÊN QUAN
# =========================================================
def remove_irrelevant_content(text):

    remove_patterns = [

        r"giao hàng nhanh",
        r"đóng gói cẩn thận",
        r"ship nhanh",
        r"nhận hàng",
        r"đặt hàng"

    ]

    for pattern in remove_patterns:

        text = re.sub(
            pattern,
            "",
            text
        )

    return text



# =========================================================
# XÓA KHOẢNG TRẮNG THỪA
# =========================================================
def remove_extra_spaces(text):

    return re.sub(
        r"\s+",
        " ",
        text
    ).strip()



# =========================================================
# CLEAN TEXT PIPELINE
# =========================================================
def clean_text(text):

    # Xử lý NaN
    if pd.isna(text):
        return ""

    # String
    text = str(text)

    # Lowercase
    text = text.lower()

    # Remove username
    text = remove_username(text)

    # Remove links
    text = remove_links(text)

    # Remove phone
    text = remove_phone_numbers(text)

    # Remove emoji
    text = remove_emoji(text)

    # Remove special chars
    text = remove_special_characters(text)

    # Remove Shopee UI
    text = remove_shopee_ui_text(text)

    # Remove irrelevant content
    text = remove_irrelevant_content(text)

    # Normalize slang
    text = normalize_slang(text)

    # Remove extra spaces
    text = remove_extra_spaces(text)

    return text



# =========================================================
# MAIN
# =========================================================
def main():

    print("===================================")
    print("READING RAW DATA...")
    print("===================================")

    # =====================================================
    # ĐỌC FILE RAW
    # =====================================================
    df = pd.read_csv(

        r"D:\cosmetic_sentiment_project\data\raw\shoppe\raw_reviews.csv",

        encoding="utf-8",

        encoding_errors="ignore"
    )



    # =====================================================
    # HIỂN THỊ CỘT
    # =====================================================
    print("Columns:")
    print(df.columns)



    # =====================================================
    # CLEAN REVIEW
    # =====================================================
    print("===================================")
    print("CLEANING REVIEWS...")
    print("===================================")

    df["cleaned_review"] = (

        df["Review"]

        .astype(str)

        .apply(clean_text)
    )



    # =====================================================
    # XÓA REVIEW RỖNG
    # =====================================================
    df = df[
        df["cleaned_review"].str.len() > 0
    ]



    # =====================================================
    # XÓA REVIEW QUÁ NGẮN
    #
    # Ví dụ:
    # "ok"
    # "đẹp"
    # =====================================================
    df = df[
        df["cleaned_review"]
        .str.split()
        .str.len() >= 3
    ]



    # =====================================================
    # XÓA DUPLICATE
    # =====================================================
    df.drop_duplicates(

        subset=["cleaned_review"],

        inplace=True
    )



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

        r"D:\cosmetic_sentiment_project\data\intermediate"
        r"\cleaned_raw_reviews.csv"
    )

    df.to_csv(

        output_path,

        index=False,

        encoding="utf-8-sig"
    )



    # =====================================================
    # THỐNG KÊ
    # =====================================================
    print("===================================")
    print("RAW CLEANING COMPLETED")
    print("===================================")

    print(f"Total reviews: {len(df)}")

    print("Saved file:")
    print(output_path)

    print("===================================")



# =========================================================
# ENTRY POINT
# =========================================================
if __name__ == "__main__":

    main()