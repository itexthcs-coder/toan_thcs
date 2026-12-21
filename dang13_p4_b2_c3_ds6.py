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

def bt_dang13_p4_b2_c3_ds6(self):
    # M = (-a) + b + (-c) + d (where -a + (-c) = -100 or -200, b + d = 100)
    k1 = random.choice([100, 200, 300])
    a = random.randint(35, 85)
    c = k1 - a
    b = random.randint(25, 75)
    d = 100 - b + random.choice([-15, 25, 35])
    m_val = -a + b + (-c) + d

    # N = e - (-f) - g + (-h)
    e = random.randint(120, 250)
    f = 300 - e
    g = random.randint(40, 95)
    h = 200 - g
    n_val = e - (-f) - g + (-h)
    if m_val == n_val:
        d += 10
        m_val += 10

    cmp_str = "$M > N$" if m_val > n_val else "$M < N$"
    diff_mn = m_val - n_val
    diff_nm = n_val - m_val

    noidungcauhoi = (
        "Cho hai biểu thức:\\\\"
        "$M = (-%s) + %s + (-%s) + %s$;\\\\"
        "$N = %s - (-%s) - %s + (-%s)$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính giá trị của $M$ và $N$ một cách hợp lí.\n"
        "\\item So sánh $M$ và $N$, rồi tính cả hai hiệu $M - N$ và $N - M$.\n"
        "\\end{enumEX}"
        % (a, b, c, d, e, f, g, h)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính hợp lí $M$ và $N$:\\\\"
        "$M = [(-%s) + (-%s)] + (%s + %s) = (-%s) + %s = %s$.\\\\"
        "Đưa các phép trừ trong $N$ về phép cộng với số đối:\\\\"
        "$N = %s + %s + (-%s) + (-%s) = (%s + %s) + [(-%s) + (-%s)] = %s + (-%s) = %s$.\n"
        "\\item Vì $%s %s %s$ nên %s.\\\\"
        "Ta có:\\\\"
        "$M - N = %s - %s = %s$;\\\\"
        "$N - M = %s - %s = %s$.\n"
        "\\end{enumEX}"
        % (a, c, b, d, k1, b + d, m_val,
           e, f, g, h, e, f, g, h, e + f, g + h, n_val,
           m_val, (">" if m_val > n_val else "<"), n_val, cmp_str,
           fmt_p(m_val), fmt_p(n_val), diff_mn,
           fmt_p(n_val), fmt_p(m_val), diff_nm)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
