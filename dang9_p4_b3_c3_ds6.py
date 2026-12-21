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

def bt_dang9_p4_b3_c3_ds6(self):
    k = random.choice([1, 2, 3, 4])
    a_val = 3 * k
    top_m = -2 * k
    top_r = -1 * k
    mid_l = -4 * k
    b_val = 0
    c_val = 4 * k
    d_val = 1 * k
    e_val = 2 * k
    g_val = -3 * k
    expr_val = (a_val + c_val) - (e_val + g_val)

    tbl = (
        "\\begin{center}\n"
        "\\begin{tabular}{|c|c|c|}\n"
        "\\hline\n"
        "$a$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "$%s$ & $b$ & $c$ \\\\\n"
        "\\hline\n"
        "$d$ & $e$ & $g$ \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
        % (top_m, top_r, mid_l)
    )

    noidungcauhoi = (
        "Cho bảng $3 \\times 3$ ô vuông dưới đây, biết tổng các số trong mỗi hàng, mỗi cột và mỗi đường chéo đều bằng $0$:\n"
        + tbl +
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính tổng tất cả $9$ số trong bảng, rồi lần lượt tìm các số $a, d, b$.\n"
        "\\item Tìm tiếp các số $c, e, g$ và áp dụng quy tắc dấu ngoặc để tính $(a + c) - (e + g)$.\n"
        "\\end{enumEX}"
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Bảng có $3$ hàng, mỗi hàng có tổng bằng $0$ nên tổng của cả $9$ số trong bảng bằng $0 + 0 + 0 = 0$.\\\\"
        "- Từ hàng $1$: $a + (%s) + (%s) = 0 \\Rightarrow a - %s = 0 \\Rightarrow a = %s$.\\\\"
        "- Từ cột $1$: $%s + (%s) + d = 0 \\Rightarrow (%s) + d = 0 \\Rightarrow d = %s$.\\\\"
        "- Từ đường chéo phụ: $(%s) + b + %s = 0 \\Rightarrow b + 0 = 0 \\Rightarrow b = 0$.\n"
        "\\item Tìm tiếp $c, e, g$:\\\\"
        "- Từ hàng $2$: $(%s) + 0 + c = 0 \\Rightarrow c = %s$.\\\\"
        "- Từ đường chéo chính: $%s + 0 + g = 0 \\Rightarrow g = %s$.\\\\"
        "- Từ hàng $3$: $%s + e + (%s) = 0 \\Rightarrow e + (%s) = 0 \\Rightarrow e = %s$.\\\\"
        "Khi đó $(a + c) - (e + g) = (%s + %s) - (%s + (%s)) = %s - (%s) = %s$."
        "\n\\end{enumEX}"
        % (top_m, top_r, -top_m - top_r, a_val,
           a_val, mid_l, a_val + mid_l, d_val,
           top_r, d_val,
           mid_l, c_val,
           a_val, g_val,
           d_val, g_val, d_val + g_val, e_val,
           a_val, c_val, e_val, g_val, a_val + c_val, e_val + g_val, expr_val)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
