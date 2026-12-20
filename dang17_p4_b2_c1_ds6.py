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

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

ROMAN_30 = {
    1: 'I', 2: 'II', 3: 'III', 4: 'IV', 5: 'V',
    6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX', 10: 'X',
    11: 'XI', 12: 'XII', 13: 'XIII', 14: 'XIV', 15: 'XV',
    16: 'XVI', 17: 'XVII', 18: 'XVIII', 19: 'XIX', 20: 'XX',
    21: 'XXI', 22: 'XXII', 23: 'XXIII', 24: 'XXIV', 25: 'XXV',
    26: 'XXVI', 27: 'XXVII', 28: 'XXVIII', 29: 'XXIX', 30: 'XXX',
}

def bt_dang17_p4_b2_c1_ds6(self):
    a1, b1, c1 = random.randint(4, 9), random.randint(2, 8), random.randint(3, 9)
    tong_1 = a1 * 1000 + b1 * 100 + c1 * 10

    a2, b2, c2 = random.randint(2, 6), random.randint(1, 8), random.randint(2, 9)
    tong_2 = a2 * 1000 + b2 * 100 + c2 * 10

    noidungcauhoi = (
        """Trong một cửa hàng bánh kẹo, người ta đóng gói kẹo theo quy tắc: mỗi gói có $10$ cái kẹo; mỗi hộp có $10$ gói; mỗi thùng có $10$ hộp.
\\begin{enumEX}[a)]{1}
\\item Một người mua $%s$ thùng, $%s$ hộp và $%s$ gói kẹo. Hỏi người đó đã mua tất cả bao nhiêu cái kẹo?
\\item Một khách hàng khác đặt mua chính xác $%s$ cái kẹo. Biết cửa hàng chỉ bán theo thùng, hộp hoặc gói (không bán lẻ từng cái). Hỏi cửa hàng cần giao bao nhiêu thùng, bao nhiêu hộp và bao nhiêu gói để số lượng thùng và hộp là nhiều nhất có thể?
\\end{enumEX}"""
        % (str(a1), str(b1), str(c1), fmt_int_space(tong_2))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Mỗi gói có $10$ cái kẹo; mỗi hộp có $10 \\cdot 10 = 100$ cái kẹo; mỗi thùng có $10 \\cdot 100 = 1\\,000$ cái kẹo.\\\\
Tổng số cái kẹo người thứ nhất đã mua là:\\\\
$(%s \\cdot 1\\,000) + (%s \\cdot 100) + (%s \\cdot 10) = %s$ (cái kẹo).
\\item Biểu diễn số $%s$ thành tổng giá trị các chữ số:\\\\
$%s = (%s \\cdot 1\\,000) + (%s \\cdot 100) + (%s \\cdot 10)$.\\\\
Vậy để số thùng và hộp là nhiều nhất có thể, cửa hàng cần giao: $%s$ thùng, $%s$ hộp và $%s$ gói kẹo.
\\end{enumEX}"""
        % (str(a1), str(b1), str(c1), fmt_int_space(tong_1),
           fmt_int_space(tong_2), fmt_int_space(tong_2), str(a2), str(b2), str(c2),
           str(a2), str(b2), str(c2))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
