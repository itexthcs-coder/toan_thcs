# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def bt_dang17_p4_b3_c3_ds6(self):
    d_grand = Decimal(random.choice(['1.5', '2.0', '2.5']))
    d_an = Decimal(random.choice(['-1.25', '-1.5', '-1.75']))
    d_binh = Decimal(random.choice(['-2.0', '-2.25', '-2.5']))
    diff_ga = (d_grand - d_an).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

    delta_inc = Decimal(random.choice(['0.5', '0.75']))
    delta_dec = Decimal('0.25')
    an_new = (d_an - (delta_inc - delta_dec)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    binh_new = (d_binh + delta_dec).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

    noidungcauhoi = (
        "Quy ước số nguyên âm hoặc số thập phân âm chỉ độ cận thị, số dương chỉ độ lão thị (viễn thị), đơn vị dioptre. Kết quả khám mắt của ba người trong một gia đình là: Ông ngoại $+%s$ dioptre; bạn An $%s$ dioptre; bạn Bình $%s$ dioptre.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Nêu ý nghĩa thị lực của từng người và tính độ chênh lệch giữa số đo của ông ngoại với bạn An.\n"
        "\\item Một năm sau, độ kính của bạn An thay đổi một lượng bằng $-(%s - %s)$ dioptre, còn bạn Bình giảm độ cận nên số đo tăng thêm $+%s$ dioptre. Áp dụng quy tắc dấu ngoặc để tính số đo kính mới của An và Bình.\n"
        "\\end{enumEX}"
        % (fmt_num(d_grand), fmt_num(d_an), fmt_num(d_binh),
           fmt_num(delta_inc), fmt_num(delta_dec), fmt_num(delta_dec))
    )

    net_an = (-(delta_inc - delta_dec)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Ý nghĩa: Ông ngoại bị lão thị (viễn thị) $%s$ dioptre; bạn An bị cận thị $%s$ dioptre; bạn Bình bị cận thị $%s$ dioptre.\\\\"
        "Độ chênh lệch giữa số đo của ông ngoại và bạn An là:\\\\"
        "$%s - (%s) = %s + %s = %s$ (dioptre).\n"
        "\\item Số đo kính mới của mỗi bạn là:\\\\"
        "- Bạn An: $%s - (%s - %s) = %s - %s + %s = %s + (%s) = %s$ (dioptre).\\\\"
        "- Bạn Bình: $%s + %s = %s$ (dioptre)."
        "\n\\end{enumEX}"
        % (fmt_num(d_grand), fmt_num(-d_an), fmt_num(-d_binh),
           fmt_num(d_grand), fmt_num(d_an), fmt_num(d_grand), fmt_num(-d_an), fmt_num(diff_ga),
           fmt_num(d_an), fmt_num(delta_inc), fmt_num(delta_dec),
           fmt_num(d_an), fmt_num(delta_inc), fmt_num(delta_dec),
           fmt_num(d_an), fmt_num(net_an), fmt_num(an_new),
           fmt_num(d_binh), fmt_num(delta_dec), fmt_num(binh_new))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
