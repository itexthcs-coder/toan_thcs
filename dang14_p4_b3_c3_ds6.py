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

def bt_dang14_p4_b3_c3_ds6(self):
    k = random.randint(1500, 3500)
    d1 = random.randint(2, 8)
    m = random.randint(210, 480)
    d2 = random.randint(9, 25)
    a, b, c, d = k + d1, m + d2, k, m
    p_val = d1 + d2

    n_big = random.randint(1200, 2800)
    p1 = random.randint(15, 45)
    p2 = random.randint(10, 35)
    p3 = random.randint(8, 25)
    q_val = p1 + p2 - p3
    if p_val == q_val:
        p1 += 3
        q_val += 3

    noidungcauhoi = (
        "Cho hai biểu thức sau:\\\\"
        "$P = %s + %s - %s - %s$;\\\\"
        "$Q = (%s + %s) - (%s - %s) - %s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Áp dụng quy tắc dấu ngoặc và tính chất giao hoán, kết hợp để tính hợp lí giá trị của $P$ và $Q$.\n"
        "\\item So sánh $P$ và $Q$, rồi tính hiệu giữa số lớn hơn và số nhỏ hơn.\n"
        "\\end{enumEX}"
        % (a, b, c, d, n_big, p1, n_big, p2, p3)
    )

    cmp_str = "$P > Q$" if p_val > q_val else "$P < Q$"
    diff_hi_lo = abs(p_val - q_val)
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Đổi vị trí các số hạng kèm dấu và nhóm cặp hợp lí:\\\\"
        "$P = (%s - %s) + (%s - %s) = %s + %s = %s$.\\\\"
        "Bỏ dấu ngoặc biểu thức $Q$:\\\\"
        "$Q = %s + %s - %s + %s - %s = (%s - %s) + (%s + %s - %s) = 0 + %s = %s$.\n"
        "\\item Vì $%s %s %s$ nên %s.\\\\"
        "Hiệu giữa số lớn hơn và số nhỏ hơn là: $%s - %s = %s$."
        "\n\\end{enumEX}"
        % (a, c, b, d, d1, d2, p_val,
           n_big, p1, n_big, p2, p3, n_big, n_big, p1, p2, p3, q_val, q_val,
           p_val, (">" if p_val > q_val else "<"), q_val, cmp_str,
           max(p_val, q_val), min(p_val, q_val), diff_hi_lo)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
