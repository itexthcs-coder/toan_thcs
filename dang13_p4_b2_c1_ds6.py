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

def bt_dang13_p4_b2_c1_ds6(self):
    S = random.randint(12, 24)
    # Số lớn nhất có 4 chữ số tổng = S: dồn 9 từ hàng nghìn xuống
    rem_max = S
    a_max = min(9, rem_max); rem_max -= a_max
    b_max = min(9, rem_max); rem_max -= b_max
    c_max = min(9, rem_max); rem_max -= c_max
    d_max = rem_max
    max_n = 1000 * a_max + 100 * b_max + 10 * c_max + d_max

    # Số nhỏ nhất có 4 chữ số tổng = S: đặt 1 ở hàng nghìn, dồn 9 từ hàng đơn vị lên
    rem_min = S - 1
    d_min = min(9, rem_min); rem_min -= d_min
    c_min = min(9, rem_min); rem_min -= c_min
    b_min = rem_min
    min_n = 1000 + 100 * b_min + 10 * c_min + d_min
    hieu = max_n - min_n

    noidungcauhoi = (
        """Xét các số tự nhiên có bốn chữ số mà tổng tất cả các chữ số của mỗi số đều bằng $%s$.
\\begin{enumEX}[a)]{1}
\\item Tìm số tự nhiên lớn nhất và số tự nhiên nhỏ nhất thỏa mãn điều kiện trên.
\\item Tính hiệu giữa số lớn nhất và số nhỏ nhất vừa tìm được ở câu a).
\\end{enumEX}"""
        % str(S)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Lập luận tìm từng số:
\\begin{itemize}
\\item Để số có $4$ chữ số là \\textbf{lớn nhất}, ta ưu tiên chọn chữ số ở hàng cao nhất (hàng nghìn) lớn nhất có thể ($9$), rồi dồn tiếp sang hàng trăm, hàng chục, hàng đơn vị. Vì $%s = %s + %s + %s + %s$ nên số lớn nhất là $%s$.
\\item Để số có $4$ chữ số là \\textbf{nhỏ nhất}, chữ số hàng nghìn phải khác $0$ và nhỏ nhất có thể ($1$), rồi dồn phần tổng còn lại ($%s - 1 = %s$) vào các hàng thấp nhất có thể ($9$ ở hàng đơn vị, rồi hàng chục...). Vì $%s = 1 + %s + %s + %s$ nên số nhỏ nhất là $%s$.
\\end{itemize}
\\item Hiệu giữa số lớn nhất và số nhỏ nhất là:\\\\
$%s - %s = %s$.
\\end{enumEX}"""
        % (str(S), str(a_max), str(b_max), str(c_max), str(d_max), fmt_int_space(max_n),
           str(S), str(S - 1), str(S), str(b_min), str(c_min), str(d_min), fmt_int_space(min_n),
           fmt_int_space(max_n), fmt_int_space(min_n), fmt_int_space(hieu))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
