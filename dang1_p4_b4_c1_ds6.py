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

def bt_dang1_p4_b4_c1_ds6(self):
    a1 = random.randint(25400, 85900)
    b1 = random.randint(12350, 48750)
    s1 = a1 + b1

    a2 = random.randint(115400, 589600)
    b2 = random.randint(24150, 89750)
    h2 = a2 - b2

    noidungcauhoi = (
        """Thực hiện các phép tính sau rồi kiểm tra lại kết quả bằng phép tính ngược:
\\begin{enumEX}[a)]{1}
\\item $%s + %s$;
\\item $%s - %s$.
\\end{enumEX}"""
        % (fmt_int_space(a1), fmt_int_space(b1), fmt_int_space(a2), fmt_int_space(b2))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Thực hiện phép cộng: $%s + %s = %s$.\\\\
Kiểm tra lại bằng phép trừ: $%s - %s = %s$ (đúng bằng số hạng ban đầu).
\\item Thực hiện phép trừ (vì $%s \\ge %s$): $%s - %s = %s$.\\\\
Kiểm tra lại bằng phép cộng: $%s + %s = %s$ (đúng bằng số bị trừ ban đầu).
\\end{enumEX}"""
        % (
            fmt_int_space(a1), fmt_int_space(b1), fmt_int_space(s1),
            fmt_int_space(s1), fmt_int_space(b1), fmt_int_space(a1),
            fmt_int_space(a2), fmt_int_space(b2), fmt_int_space(a2), fmt_int_space(b2), fmt_int_space(h2),
            fmt_int_space(h2), fmt_int_space(b2), fmt_int_space(a2),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
