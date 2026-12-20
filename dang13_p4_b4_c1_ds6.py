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

def bt_dang13_p4_b4_c1_ds6(self):
    diff_ac = random.randint(2, 6)
    c = random.randint(1, 9 - diff_ac)
    a = c + diff_ac
    b = random.randint(0, 9)
    n1 = a * 100 + b * 10 + c
    n2 = c * 100 + b * 10 + a
    hieu = n1 - n2

    noidungcauhoi = (
        """Cho số có ba chữ số $\\overline{abc}$ với $a > c \\ge 1$.
\\begin{enumEX}[a)]{1}
\\item Bằng cách phân tích cấu tạo thập phân, chứng tỏ rằng hiệu $\\overline{abc} - \\overline{cba}$ luôn bằng $99 \\cdot (a - c)$.
\\item Áp dụng kết quả câu a) để tính nhanh $%s - %s$ và tìm hiệu $a - c$ nếu biết $\\overline{abc} - \\overline{cba} = %s$.
\\end{enumEX}"""
        % (n1, n2, 99 * (diff_ac + 1) if diff_ac < 6 else 99 * (diff_ac - 1))
    )
    k_val = (diff_ac + 1) if diff_ac < 6 else (diff_ac - 1)
    target_h = 99 * k_val

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Ta có:\\\\
$\\overline{abc} = 100a + 10b + c$ và $\\overline{cba} = 100c + 10b + a$.\\\\
Do đó $\\overline{abc} - \\overline{cba} = (100a + 10b + c) - (100c + 10b + a) = (100a - a) + (10b - 10b) - (100c - c)$\\\\
$= 99a - 99c = 99 \\cdot (a - c)$.
\\item Áp dụng công thức với $%s - %s$: ta có $a = %s, c = %s$, nên $%s - %s = 99 \\cdot (%s - %s) = 99 \\cdot %s = %s$.\\\\
Nếu $\\overline{abc} - \\overline{cba} = %s$, thì $99 \\cdot (a - c) = %s \\Rightarrow a - c = %s : 99 = %s$.
\\end{enumEX}"""
        % (n1, n2, a, c, n1, n2, a, c, diff_ac, hieu, target_h, target_h, target_h, k_val)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
