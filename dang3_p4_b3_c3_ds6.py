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

def bt_dang3_p4_b3_c3_ds6(self):
    big1 = random.randint(1200, 2900)
    big2 = random.randint(3100, 4800)
    b = random.randint(110, 240)
    c = random.randint(45, 95)
    d = random.randint(25, 80)
    e = random.randint(15, 65)
    m_val = b - c - d + e

    p = random.randint(30, 85)
    q = random.randint(18, 60)
    n_val = p - q

    noidungcauhoi = (
        "Cho hai biểu thức:\\\\"
        "$M = (-%s + %s) + (%s - %s) - (%s - %s)$;\\\\"
        "$N = (%s - %s) - (-%s + %s)$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Áp dụng quy tắc dấu ngoặc và tính chất của phép cộng để tính hợp lí giá trị của $M$ và $N$.\n"
        "\\item Tính tổng $M + N$ và hiệu $M - N$.\n"
        "\\end{enumEX}"
        % (big1, b, big1, c, d, e, p, big2, big2, q)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Bỏ dấu ngoặc và nhóm các cặp số đối nhau:\\\\"
        "$M = -%s + %s + %s - %s - %s + %s = (-%s + %s) + (%s - %s - %s + %s) = 0 + (%s) = %s$.\\\\"
        "$N = %s - %s + %s - %s = (%s - %s) + (-%s + %s) = %s + 0 = %s$.\n"
        "\\item Ta có:\\\\"
        "$M + N = %s + %s = %s$;\\\\"
        "$M - N = %s - %s = %s$."
        "\n\\end{enumEX}"
        % (big1, b, big1, c, d, e, big1, big1, b, c, d, e, m_val, m_val,
           p, big2, big2, q, p, q, big2, big2, n_val, n_val,
           fmt_p(m_val), fmt_p(n_val), m_val + n_val,
           fmt_p(m_val), fmt_p(n_val), m_val - n_val)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
