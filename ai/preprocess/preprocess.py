# =========================================================
# FILE: preprocess.py
#
# Mục đích:
# Chứa các hàm xử lý NLP cho dữ liệu review mỹ phẩm
#
# Chức năng:
# - Lowercase
# - Normalize slang
# - Normalize typo
# - Remove repeated characters
# - Remove duplicate words
# - Remove extra spaces
# - Vietnamese word segmentation
#
# Dùng cho:
# PhoBERT / ABSA / Sentiment Analysis
# =========================================================



# =========================================================
# IMPORT
# =========================================================
import re

from underthesea import word_tokenize

import sys
import os



# =========================================================
# ADD PATH DICTIONARIES
# =========================================================
sys.path.append(
    os.path.abspath("data/dictionaries")
)



# =========================================================
# IMPORT DICTIONARIES
# =========================================================
from slang_dict import slang_dict



# =========================================================
# CHUẨN HÓA SLANG
#
# Ví dụ:
# cx -> cũng
# srm -> sữa rửa mặt
# mun -> mụn
# =========================================================
def normalize_slang(text):

    # tách từng từ
    words = text.split()

    normalized_words = []

    # duyệt từng từ
    for word in words:

        # nếu có trong slang_dict
        # thì thay thế
        normalized_words.append(

            slang_dict.get(word, word)
        )

    return " ".join(normalized_words)



# =========================================================
# CHUẨN HÓA TYPO THƯỜNG GẶP
#
# Ví dụ:
# kiem soat dau -> kiểm soát dầu
# trij munj -> trị mụn
# =========================================================
def normalize_common_typos(text):

    typo_dict = {

        # =================================================
        # KHÔNG DẤU
        # =================================================
        "tri mun": "trị mụn",

        "giam mun": "giảm mụn",

        "kiem soat dau": "kiểm soát dầu",

        "da mun": "da mụn",

        "tham nhanh": "thấm nhanh",

        "cap am": "cấp ẩm",

        "lam sach": "làm sạch",

        "duong am": "dưỡng ẩm",

        "thoi gian": "thời gian",



        # =================================================
        # GÕ SAI TELEX/VNI
        # =================================================
        "trij munj": "trị mụn",

        "duowng am": "dưỡng ẩm",

        "thoiw gian": "thời gian",



        # =================================================
        # SOCIAL TYPO
        # =================================================
        "tottt": "tốt",

        "thommm": "thơm",

        "deppp": "đẹp",

        "mụnnn": "mụn"
    }

    # duyệt từng typo
    for wrong, correct in typo_dict.items():

        text = text.replace(

            wrong,

            correct
        )

    return text



# =========================================================
# XÓA KÝ TỰ LẶP
#
# Ví dụ:
# lunnnn -> lun
# đẹpppp -> đẹp
# =========================================================
def remove_repeated_characters(text):

    return re.sub(

        r'(.)\1{2,}',

        r'\1',

        text
    )



# =========================================================
# XÓA TỪ TRÙNG LIÊN TIẾP
#
# Ví dụ:
# mình mình -> mình
# da da -> da
# =========================================================
def remove_duplicate_words(text):

    words = text.split()

    new_words = []

    for i, word in enumerate(words):

        if i == 0 or word != words[i - 1]:

            new_words.append(word)

    return " ".join(new_words)



# =========================================================
# XÓA KHOẢNG TRẮNG THỪA
#
# Ví dụ:
# " serum   tốt " -> "serum tốt"
# =========================================================
def remove_extra_spaces(text):

    return " ".join(text.split())



# =========================================================
# TÁCH TỪ TIẾNG VIỆT
#
# Ví dụ:
# kem chống nắng -> kem_chống_nắng
# dưỡng ẩm -> dưỡng_ẩm
# =========================================================
def word_segmentation(text):

    return word_tokenize(

        text,

        format="text"
    )



# =========================================================
# HÀM CLEAN TEXT CHÍNH
# =========================================================
def clean_text(text):

    # =====================================================
    # CHUYỂN THÀNH CHỮ THƯỜNG
    # =====================================================
    text = text.lower()



    # =====================================================
    # CHUẨN HÓA SLANG
    # =====================================================
    text = normalize_slang(text)



    # =====================================================
    # CHUẨN HÓA TYPO
    # =====================================================
    text = normalize_common_typos(text)



    # =====================================================
    # XÓA KÝ TỰ LẶP
    # =====================================================
    text = remove_repeated_characters(text)



    # =====================================================
    # XÓA TỪ TRÙNG
    # =====================================================
    text = remove_duplicate_words(text)



    # =====================================================
    # XÓA SPACE THỪA
    # =====================================================
    text = remove_extra_spaces(text)



    # =====================================================
    # TÁCH TỪ TIẾNG VIỆT
    # =====================================================
    text = word_segmentation(text)



    return text