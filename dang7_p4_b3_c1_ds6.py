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
def bt_dang7_p4_b3_c1_ds6(self):
    base = random.randint(10, 40)
    vals = [base, base + 3, base + 7, base + 12]
    # True order: d < a < b < c
    shuffled = vals[:]
    random.shuffle(shuffled)
    set_str = "; ".join(str(v) for v in shuffled)

    noidungcauhoi = (
        """Cho bốn số tự nhiên $a, b, c, d$ đôi một khác nhau thỏa mãn đồng thời các điều kiện: $a < b$; $d < a$ và $b < c$.
\\begin{enumEX}[a)]{1}
\\item Áp dụng tính chất bắc cầu để sắp xếp bốn số $a, b, c, d$ theo thứ tự từ bé đến lớn.
\\item Biết bốn số $a, b, c, d$ là các phần tử của tập hợp $S = \\{%s\\}$. Hãy xác định giá trị cụ thể của mỗi số $a, b, c, d$.
\\end{enumEX}"""
        % (set_str)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Từ giả thiết ta có $d < a$ và $a < b$. Theo tính chất bắc cầu suy ra $d < a < b$.\\
Mặt khác, $b < c$, kết hợp lại theo tính chất bắc cầu ta được:\\
$d < a < b < c$.\\
Vậy thứ tự bốn số từ bé đến lớn là: $d; a; b; c$.
\\item Sắp xếp các phần tử của tập hợp $S$ theo thứ tự từ bé đến lớn ta được:\\
$%s < %s < %s < %s$.\\
Đối chiếu với thứ tự $d < a < b < c$ ở câu a), ta xác định được:\\
$d = %s$; $a = %s$; $b = %s$; $c = %s$.
\\end{enumEX}"""
        % (
            str(vals[0]), str(vals[1]), str(vals[2]), str(vals[3]),
            str(vals[0]), str(vals[1]), str(vals[2]), str(vals[3]),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
