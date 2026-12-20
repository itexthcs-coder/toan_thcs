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

def bt_dang11_p4_b2_c1_ds6(self):
    y1, r1 = random.choice([(1945, 'MCMXLV'), (1975, 'MCMLXXV'), (1990, 'MCMXC')])
    y2, r2 = random.choice([(2024, 'MMXXIV'), (2025, 'MMXXV'), (2019, 'MMXIX')])
    hieu = y2 - y1

    noidungcauhoi = (
        """Trong hệ La Mã mở rộng (gồm các chữ số $\\text{I, V, X, L, C, D, M}$), xét các quy tắc viết số La Mã:
\\begin{enumEX}[a)]{1}
\\item Giải thích vì sao các cách viết $\\text{XXXX}$, $\\text{VV}$, $\\text{LXXXX}$ là sai quy tắc và viết lại cho đúng.
\\item Đổi hai số La Mã $\\text{%s}$ và $\\text{%s}$ sang hệ thập phân, sau đó tính hiệu $\\text{%s} - \\text{%s}$.
\\end{enumEX}"""
        % (r1, r2, r2, r1)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Theo quy tắc hệ La Mã: mỗi chữ số $\\text{V, L, D}$ chỉ xuất hiện tối đa $1$ lần; mỗi chữ số $\\text{I, X, C, M}$ không được lặp quá $3$ lần liên tiếp. Do đó:
\\begin{itemize}
\\item $\\text{XXXX}$ sai vì chữ số $\\text{X}$ lặp $4$ lần liên tiếp; viết đúng cho số $40$ là $\\text{XL}$.
\\item $\\text{VV}$ sai vì chữ số $\\text{V}$ lặp $2$ lần; viết đúng cho số $10$ là $\\text{X}$.
\\item $\\text{LXXXX}$ sai vì chữ số $\\text{X}$ lặp $4$ lần liên tiếp; viết đúng cho số $90$ là $\\text{XC}$.
\\end{itemize}
\\item Đổi hai số La Mã sang hệ thập phân:\\\\
$\\text{%s} = %s$;\\\\
$\\text{%s} = %s$.\\\\
Hiệu của hai số là: $%s - %s = %s$.
\\end{enumEX}"""
        % (r1, str(y1), r2, str(y2), str(y2), str(y1), str(hieu))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
