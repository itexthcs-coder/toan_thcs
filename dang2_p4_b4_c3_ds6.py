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

def bt_dang2_p4_b4_c3_ds6(self):
    a = -random.choice([3, 4, 5, 6, 7])
    b = random.randint(15, 35)
    c = -random.randint(5, 14)
    m_val = a * (b + c)

    d = random.choice([4, 5, 6, 8])
    e = random.randint(20, 45)
    f = random.randint(8, 19)
    n_val = (-d) * (e - f)

    noidungcauhoi = (
        "Cho hai biểu thức $M = %s \\cdot [%s + (%s)]$ và $N = (-%s) \\cdot (%s - %s)$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính giá trị của $M$ theo hai cách: Cách $1$ tính trong ngoặc trước; Cách $2$ sử dụng tính chất phân phối của phép nhân đối với phép cộng.\n"
        "\\item Tính giá trị của $N$ theo tính chất phân phối đối với phép trừ và tính tổng $M + N$.\n"
        "\\end{enumEX}"
        % (fmt_p(a), b, c, d, e, f)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính $M$ theo hai cách:\\\\"
        "- \\textit{Cách 1 (tính trong ngoặc trước):}\\\\"
        "$M = %s \\cdot (%s) = %s$.\\\\"
        "- \\textit{Cách 2 (tính chất phân phối):}\\\\"
        "$M = %s \\cdot %s + %s \\cdot (%s) = (%s) + %s = %s$.\\\\"
        "Cả hai cách đều cho $M = %s$.\n"
        "\\item Áp dụng tính chất phân phối đối với phép trừ:\\\\"
        "$N = (-%s) \\cdot %s - (-%s) \\cdot %s = (%s) - (%s) = %s + %s = %s$.\\\\"
        "Tổng $M + N = (%s) + (%s) = %s$."
        "\n\\end{enumEX}"
        % (fmt_p(a), b + c, m_val,
           fmt_p(a), b, fmt_p(a), c, a * b, a * c, m_val, m_val,
           d, e, d, f, -d * e, -d * f, -d * e, d * f, n_val,
           m_val, n_val, m_val + n_val)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
