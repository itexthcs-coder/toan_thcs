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

def bt_dang4_p4_b5_c3_ds6(self):
    k = random.choice([4, 5, 6])
    lo = -k * random.randint(4, 5)
    hi = k * random.randint(3, 4)
    elems = [x_v for x_v in range(lo, hi) if x_v % k == 0]
    neg_c = len([v for v in elems if v < 0])
    pos_c = len([v for v in elems if v > 0])
    tot = sum(elems)

    noidungcauhoi = (
        "Cho tập hợp $M = \\{x \\in \\mathbb{Z} \\mid x \\;\\vdots\\; %s \\text{ và } %s \\le x < %s\\}$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Viết tập hợp $M$ bằng cách liệt kê các phần tử và cho biết trong $M$ có bao nhiêu số nguyên âm, bao nhiêu số nguyên dương.\n"
        "\\item Sử dụng tính chất ghép cặp hai số đối nhau để tính hợp lí tổng tất cả các phần tử của $M$.\n"
        "\\end{enumEX}"
        % (k, lo, hi)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Lần lượt nhân $%s$ với các số nguyên phù hợp để nằm trong miền $%s \\le x < %s$, ta được:\\\\"
        "$M = \\{%s\\}$.\\\\"
        "Trong tập hợp $M$ có $%s$ số nguyên âm, $%s$ số nguyên dương và $1$ số $0$.\n"
        "\\item Ghép các cặp số đối nhau trong $M$ (từ $-%s$ đến $%s$), mỗi cặp có tổng bằng $0$.\\\\"
        "Các phần tử còn dư chưa ghép cặp cho tổng là: $%s = %s$."
        "\n\\end{enumEX}"
        % (k, lo, hi, "; ".join(str(v) for v in elems),
           neg_c, pos_c,
           min(-lo, elems[-1]), min(-lo, elems[-1]),
           " + ".join(fmt_p(v) for v in elems if v < -elems[-1]), tot)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
