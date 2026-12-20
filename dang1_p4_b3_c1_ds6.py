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
def bt_dang1_p4_b3_c1_ds6(self):
    a = random.randint(1200, 8500)
    diff = random.choice([3, 4, 5, 6, 7])
    b = a - diff
    nums = [b - 1, b, b + 1, a - 1, a, a + 1]
    nums_asc = sorted(nums)
    nums_str = "; ".join(["$%s$" % fmt_int_space(v) for v in nums_asc])
    chain_asc = " < ".join([fmt_int_space(v) for v in nums_asc])
    dist = (a + 1) - (b - 1)

    noidungcauhoi = (
        """Cho hai số tự nhiên $a = %s$ và $b = %s$.
\\begin{enumEX}[a)]{1}
\\item Viết thêm số liền trước và số liền sau của mỗi số $a$ và $b$ để được sáu số tự nhiên, rồi sắp xếp sáu số đó theo thứ tự từ bé đến lớn.
\\item Trên tia số nằm ngang, điểm biểu diễn số lớn nhất và điểm biểu diễn số nhỏ nhất trong sáu số trên điểm nào nằm bên trái, điểm nào nằm bên phải và cách nhau bao nhiêu đơn vị?
\\end{enumEX}"""
        % (fmt_int_space(a), fmt_int_space(b))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Số liền trước của $%s$ là $%s$; số liền sau của $%s$ là $%s$.\\
Số liền trước của $%s$ là $%s$; số liền sau của $%s$ là $%s$.\\
Sáu số thu được là: $%s; %s; %s; %s; %s; %s$.\\
Vì $%s$, nên sắp xếp sáu số theo thứ tự từ bé đến lớn ta được:\\
%s.
\\item Trong sáu số trên, số nhỏ nhất là $%s$ và số lớn nhất là $%s$.\\
Trên tia số nằm ngang, vì $%s < %s$ nên điểm $%s$ nằm bên trái điểm $%s$ (hay điểm $%s$ nằm bên phải điểm $%s$).\\
Khoảng cách giữa hai điểm đó là: $%s - %s = %s$ (đơn vị).
\\end{enumEX}"""
        % (
            fmt_int_space(a), fmt_int_space(a - 1), fmt_int_space(a), fmt_int_space(a + 1),
            fmt_int_space(b), fmt_int_space(b - 1), fmt_int_space(b), fmt_int_space(b + 1),
            fmt_int_space(b - 1), fmt_int_space(b), fmt_int_space(b + 1),
            fmt_int_space(a - 1), fmt_int_space(a), fmt_int_space(a + 1),
            chain_asc,
            nums_str,
            fmt_int_space(b - 1), fmt_int_space(a + 1),
            fmt_int_space(b - 1), fmt_int_space(a + 1),
            fmt_int_space(b - 1), fmt_int_space(a + 1),
            fmt_int_space(a + 1), fmt_int_space(b - 1),
            fmt_int_space(a + 1), fmt_int_space(b - 1), str(dist),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
