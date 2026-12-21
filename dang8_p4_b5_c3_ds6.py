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

def bt_dang8_p4_b5_c3_ds6(self):
    p = random.choice([3, 5, 7])
    a = random.randint(2, 5)
    b = p - a
    # Part a: p : (x - a) => x - a in {-p, -1, 1, p}
    # Part b: (x + b) : (x - a) -> x + b = (x - a) + (a + b) = (x - a) + p!
    sols = sorted([a - p, a - 1, a + 1, a + p])

    b_str = ("+ %s" % b if b >= 0 else "- %s" % (-b))
    noidungcauhoi = (
        "Tìm tất cả các số nguyên $x$ thỏa mãn:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item $%s \\;\\vdots\\; (x - %s)$;\n"
        "\\item $(x %s) \\;\\vdots\\; (x - %s)$ (với $x \\neq %s$).\n"
        "\\end{enumEX}"
        % (p, a, b_str, a, a)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Để $%s \\;\\vdots\\; (x - %s)$ thì $(x - %s)$ phải là ước nguyên của $%s$.\\\\"
        "Các ước của $%s$ là $-%s; -1; 1; %s$.\\\\"
        "Giải $x - %s$ bằng từng giá trị trên, ta tìm được $x \\in \\{%s\\}$.\n"
        "\\item Ta tách $x %s = (x - %s) + %s$.\\\\"
        "Vì $(x - %s) \\;\\vdots\\; (x - %s)$, nên $(x %s) \\;\\vdots\\; (x - %s)$ khi và chỉ khi $%s \\;\\vdots\\; (x - %s)$.\\\\"
        "Theo câu a), ta thu được kết quả tương tự: $x \\in \\{%s\\}$."
        "\n\\end{enumEX}"
        % (p, a, a, p, p, p, p, a, "; ".join(str(v) for v in sols),
           b_str, a, p, a, a, b_str, a, p, a, "; ".join(str(v) for v in sols))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
