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

def bt_dang3_p4_b5_c3_ds6(self):
    pairs = [(30, -42), (24, -36), (18, -24), (20, -30), (15, -25)]
    a, b = random.choice(pairs)
    pos_a = [d for d in range(1, a + 1) if a % d == 0]
    all_a = sorted([-d for d in pos_a] + pos_a)
    pos_b = [d for d in range(1, abs(b) + 1) if abs(b) % d == 0]
    all_b = sorted([-d for d in pos_b] + pos_b)
    g = math.gcd(a, abs(b))
    pos_cd = [d for d in range(1, g + 1) if g % d == 0]
    all_cd = sorted([-d for d in pos_cd] + pos_cd)

    noidungcauhoi = (
        "Cho hai số nguyên $%s$ và $%s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tìm tập hợp tất cả các ước của $%s$ và tập hợp tất cả các ước của $%s$.\n"
        "\\item Tìm tập hợp các ước chung của $%s$ và $%s$, rồi tính tổng các ước chung dương và tìm ước chung nhỏ nhất.\n"
        "\\end{enumEX}"
        % (a, b, a, b, a, b)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tìm các ước dương rồi lấy thêm các số đối:\\\\"
        "- Các ước dương của $%s$ là $%s$, nên tập hợp tất cả các ước của $%s$ là:\\\\"
        "$\\text{Ư}(%s) = \\{%s\\}$.\\\\"
        "- Các ước dương của $%s$ là $%s$, nên tập hợp tất cả các ước của $%s$ là:\\\\"
        "$\\text{Ư}(%s) = \\{%s\\}$.\n"
        "\\item Lấy giao của hai tập hợp trên, tập hợp các ước chung của $%s$ và $%s$ là:\\\\"
        "$\\text{ƯC}(%s; %s) = \\{%s\\}$.\\\\"
        "Tổng các ước chung dương là: $%s = %s$.\\\\"
        "Ước chung nhỏ nhất của $%s$ và $%s$ là $-%s$."
        "\n\\end{enumEX}"
        % (a, "; ".join(str(v) for v in pos_a), a, a, "; ".join(str(v) for v in all_a),
           b, "; ".join(str(v) for v in pos_b), b, b, "; ".join(str(v) for v in all_b),
           a, b, a, b, "; ".join(str(v) for v in all_cd),
           " + ".join(str(v) for v in pos_cd), sum(pos_cd),
           a, b, g)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
