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

def bt_dang3_p4_b2_c1_ds6(self):
    r_nums = random.sample([9, 14, 16, 19, 23, 24, 27, 29], 3)
    d_nums = random.sample([v for v in [8, 12, 17, 18, 22, 25, 28] if v not in r_nums], 3)
    all_nums = sorted(r_nums + d_nums)

    noidungcauhoi = (
        """Thực hiện các yêu cầu sau về số La Mã (trong phạm vi từ $1$ đến $30$):
\\begin{enumEX}[a)]{1}
\\item Đọc các số La Mã sau sang hệ thập phân: $\\text{%s}$, $\\text{%s}$, $\\text{%s}$.
\\item Viết các số tự nhiên $%s; %s; %s$ bằng số La Mã, rồi sắp xếp cả sáu số đã cho (viết bằng số La Mã) theo thứ tự từ bé đến lớn.
\\end{enumEX}"""
        % (ROMAN_30[r_nums[0]], ROMAN_30[r_nums[1]], ROMAN_30[r_nums[2]],
           str(d_nums[0]), str(d_nums[1]), str(d_nums[2]))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Đổi các số La Mã sang hệ thập phân:
\\begin{itemize}
\\item $\\text{%s} = %s$;
\\item $\\text{%s} = %s$;
\\item $\\text{%s} = %s$.
\\end{itemize}
\\item Viết các số tự nhiên bằng số La Mã:
\\begin{itemize}
\\item $%s$ viết là $\\text{%s}$;
\\item $%s$ viết là $\\text{%s}$;
\\item $%s$ viết là $\\text{%s}$.
\\end{itemize}
Sắp xếp cả sáu số La Mã theo thứ tự từ bé đến lớn (tương ứng $%s$):\\\\
$\\text{%s}$; $\\text{%s}$; $\\text{%s}$; $\\text{%s}$; $\\text{%s}$; $\\text{%s}$.
\\end{enumEX}"""
        % (ROMAN_30[r_nums[0]], str(r_nums[0]),
           ROMAN_30[r_nums[1]], str(r_nums[1]),
           ROMAN_30[r_nums[2]], str(r_nums[2]),
           str(d_nums[0]), ROMAN_30[d_nums[0]],
           str(d_nums[1]), ROMAN_30[d_nums[1]],
           str(d_nums[2]), ROMAN_30[d_nums[2]],
           ', '.join(str(v) for v in all_nums),
           ROMAN_30[all_nums[0]], ROMAN_30[all_nums[1]], ROMAN_30[all_nums[2]],
           ROMAN_30[all_nums[3]], ROMAN_30[all_nums[4]], ROMAN_30[all_nums[5]])
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
