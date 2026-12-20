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

def bt_dang1_p4_b5_c1_ds6(self):
    a1 = random.randint(412, 895)
    b1 = random.randint(124, 345)
    p1 = a1 * b1

    b2 = random.randint(35, 85)
    q2 = random.randint(28, 75)
    r2 = random.randint(12, b2 - 3)
    a2 = b2 * q2 + r2

    noidungcauhoi = (
        """Thực hiện các phép tính sau rồi thử lại kết quả:
\\begin{enumEX}[a)]{1}
\\item $%s \\cdot %s$;
\\item Phép chia có dư $%s : %s$ (viết kết quả dưới dạng $a = b \\cdot q + r$ với $0 \\le r < b$).
\\end{enumEX}"""
        % (a1, b1, fmt_int_space(a2), b2)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Đặt tính nhân ta được: $%s \\cdot %s = %s$.\\\\
Thử lại bằng phép chia: $%s : %s = %s$ (đúng).
\\item Thực hiện đặt tính chia $%s$ cho $%s$, ta được thương $q = %s$ và số dư $r = %s$ (vì $0 < %s < %s$).\\\\
Viết dạng tổng quát: $%s = %s \\cdot %s + %s$.\\\\
Thử lại: $%s \\cdot %s + %s = %s + %s = %s$ (đúng).
\\end{enumEX}"""
        % (
            a1, b1, fmt_int_space(p1), fmt_int_space(p1), b1, a1,
            fmt_int_space(a2), b2, q2, r2, r2, b2,
            fmt_int_space(a2), b2, q2, r2,
            b2, q2, r2, fmt_int_space(b2 * q2), r2, fmt_int_space(a2),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
