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

def bt_dang7_p4_b2_c1_ds6(self):
    a = random.randint(2, 9)
    # Số gồm 3 chữ số a và 3 chữ số 0 xen kẽ: a0a 0a0
    M = int((str(a) + '0') * 3)
    thuong = M // a  # 101010
    map_word = {2: 'Hai', 3: 'Ba', 4: 'Bốn', 5: 'Năm', 6: 'Sáu', 7: 'Bảy', 8: 'Tám', 9: 'Chín'}
    map_low = {2: 'hai', 3: 'ba', 4: 'bốn', 5: 'năm', 6: 'sáu', 7: 'bảy', 8: 'tám', 9: 'chín'}
    read_M = '%s trăm linh %s nghìn không trăm %s mươi' % (map_word[a], map_low[a], map_low[a])
    if a == 5:
        read_M = 'Năm trăm linh năm nghìn không trăm năm mươi'
    elif a == 4:
        read_M = 'Bốn trăm linh bốn nghìn không trăm bốn mươi'

    noidungcauhoi = (
        """Một số tự nhiên $M$ được viết bởi ba chữ số $0$ và ba chữ số $%s$ nằm xen kẽ nhau.
\\begin{enumEX}[a)]{1}
\\item Hãy viết số tự nhiên $M$ (tách riêng từng lớp) và đọc số đó.
\\item Biểu diễn số $M$ thành tổng giá trị các chữ số của nó, từ đó tính thương $M : %s$.
\\end{enumEX}"""
        % (str(a), str(a))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Vì chữ số đầu tiên của $M$ phải khác $0$ nên chữ số đầu tiên từ trái sang phải là $%s$.\\\\
Đặt ba chữ số $%s$ và ba chữ số $0$ nằm xen kẽ nhau, ta được số: $M = %s$.\\\\
Số $%s$ đọc là: %s.
\\item Biểu diễn $M$ thành tổng giá trị các chữ số:\\\\
$M = (%s \\cdot 100\\,000) + (%s \\cdot 1\\,000) + (%s \\cdot 10)$.\\\\
Từ biểu diễn trên ta suy ra:\\\\
$M : %s = 100\\,000 + 1\\,000 + 10 = 101\\,010$.
\\end{enumEX}"""
        % (str(a), str(a), fmt_int_space(M), fmt_int_space(M), read_M,
           str(a), str(a), str(a), str(a))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
