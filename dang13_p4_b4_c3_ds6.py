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

def bt_dang13_p4_b4_c3_ds6(self):
    a = random.randint(4, 9)
    m = random.randint(6, 10)
    sum_1m = m * (m + 1) // 2
    k = random.randint(15, 35)
    s_val = -a * sum_1m + a * k
    comp_val = a * (-m) * 2

    noidungcauhoi = (
        "Cho biểu thức $S = (-%s) \\cdot 1 + (-%s) \\cdot 2 + \\dots + (-%s) \\cdot %s + %s \\cdot %s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Đặt thừa số chung hợp lí để tính giá trị của $S$.\n"
        "\\item Hãy so sánh $S$ với tích $T = %s \\cdot (-%s) \\cdot 2$ và tính hiệu $T - S$.\n"
        "\\end{enumEX}"
        % (a, a, a, m, a, k, a, m)
    )

    cmp_str = "$T > S$" if comp_val > s_val else ("$T < S$" if comp_val < s_val else "$T = S$")
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính tổng các số tự nhiên từ $1$ đến $%s$: $1 + 2 + \\dots + %s = \\dfrac{%s \\cdot %s}{2} = %s$.\\\\"
        "Đặt thừa số chung $-%s$ cho $%s$ tích đầu:\\\\"
        "$S = (-%s) \\cdot (1 + 2 + \\dots + %s) + %s \\cdot %s$\\\\"
        "$= (-%s) \\cdot %s + %s = %s + %s = %s$.\n"
        "\\item Ta có $T = %s \\cdot (-%s) \\cdot 2 = %s$.\\\\"
        "So sánh $%s$ và $%s$, ta được %s.\\\\"
        "Hiệu $T - S = (%s) - (%s) = %s$."
        "\n\\end{enumEX}"
        % (m, m, m, m + 1, sum_1m,
           a, m, a, m, a, k, a, sum_1m, a * k, -a * sum_1m, a * k, s_val,
           a, m, comp_val, comp_val, s_val, cmp_str, comp_val, s_val, comp_val - s_val)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
