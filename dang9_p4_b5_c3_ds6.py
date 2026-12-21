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

def bt_dang9_p4_b5_c3_ds6(self):
    p = random.choice([3, 5, 7])
    d = random.randint(2, 5)
    c = 2 * d + p
    # 2x + c = 2(x + d) + p => p : (x + d)
    sols = sorted([-p - d, -1 - d, 1 - d, p - d])
    sum_sols = sum(sols)

    noidungcauhoi = (
        "Xét điều kiện chia hết $(2x + %s) \\;\\vdots\\; (x + %s)$ với $x \\in \\mathbb{Z}, x \\neq -%s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Bằng cách tách $2x + %s = 2 \\cdot (x + %s) + %s$, hãy tìm tất cả các số nguyên $x$ thỏa mãn điều kiện chia hết trên.\n"
        "\\item Tính tổng tất cả các giá trị $x$ vừa tìm được và chỉ ra giá trị nhỏ nhất.\n"
        "\\end{enumEX}"
        % (c, d, d, c, d, p)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Ta có $2x + %s = 2 \\cdot (x + %s) + %s$.\\\\"
        "Vì $2 \\cdot (x + %s) \\;\\vdots\\; (x + %s)$, nên $(2x + %s) \\;\\vdots\\; (x + %s)$ khi và chỉ khi $%s \\;\\vdots\\; (x + %s)$, tức là $(x + %s) \\in \\{-%s; -1; 1; %s\\}$.\\\\"
        "Lần lượt trừ đi $%s$, ta tìm được $x \\in \\{%s\\}$.\n"
        "\\item Tổng tất cả các giá trị $x$ vừa tìm được là: $(%s) + (%s) + (%s) + %s = %s$.\\\\"
        "Giá trị nhỏ nhất tìm được là $x = %s$."
        "\n\\end{enumEX}"
        % (c, d, p, d, d, c, d, p, d, d, p, p,
           d, "; ".join(str(v) for v in sols),
           sols[0], sols[1], sols[2], fmt_p(sols[3]), sum_sols, sols[0])
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
