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

def bt_dang9_p4_b4_c3_ds6(self):
    a = random.randint(4, 14)
    b = random.randint(3, 12)
    c = random.randint(5, 16)
    while len({-a, b, -c}) < 3:
        c = random.randint(5, 16)
    sols = sorted([-a, b, -c])
    s_tot = sum(sols)
    p_extremes = sols[0] * sols[-1]

    noidungcauhoi = (
        "Cho phương trình tích $(x + %s) \\cdot (x - %s) \\cdot (x + %s) = 0$ với $x \\in \\mathbb{Z}$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tìm tất cả các số nguyên $x$ thỏa mãn phương trình trên.\n"
        "\\item Tính tổng tất cả các nghiệm tìm được và tích giữa nghiệm lớn nhất với nghiệm nhỏ nhất.\n"
        "\\end{enumEX}"
        % (a, b, c)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Một tích bằng $0$ khi và chỉ khi có ít nhất một thừa số bằng $0$:\\\\"
        "- $x + %s = 0 \\Rightarrow x = -%s$;\\\\"
        "- $x - %s = 0 \\Rightarrow x = %s$;\\\\"
        "- $x + %s = 0 \\Rightarrow x = -%s$.\\\\"
        "Vậy các số nguyên $x$ thỏa mãn là $x \\in \\{%s; %s; %s\\}$.\n"
        "\\item Tổng tất cả các nghiệm tìm được là: $(-%s) + %s + (-%s) = %s$.\\\\"
        "Nghiệm nhỏ nhất là $%s$, nghiệm lớn nhất là $%s$, tích của chúng là: $(%s) \\cdot %s = %s$."
        "\n\\end{enumEX}"
        % (a, a, b, b, c, c,
           sols[0], sols[1], sols[2],
           a, b, c, s_tot,
           sols[0], sols[2], sols[0], sols[2], p_extremes)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
