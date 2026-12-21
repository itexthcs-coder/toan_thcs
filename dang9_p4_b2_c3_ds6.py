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

def bt_dang9_p4_b2_c3_ds6(self):
    m = random.randint(12, 22)
    n = random.randint(8, 17)
    while m == n or abs(m - n) < 2:
        n = random.randint(8, 17)
    # -m <= x < n => integers from -m to n-1
    top = n - 1
    count_x = top - (-m) + 1
    # Sum from -m to top: if m > top, remaining are -m, -(m-1), ..., -(top+1)
    # if m <= top, remaining are (m+1), ..., top
    total = sum(range(-m, n))
    if m > top:
        rem = list(range(-m, -top))
        pair_desc = "từ $-%s$ đến $%s$" % (top, top)
        rem_str = " + ".join(fmt_p(v) for v in rem)
    else:
        rem = list(range(m + 1, top + 1))
        pair_desc = "từ $-%s$ đến $%s$" % (m, m)
        rem_str = " + ".join(str(v) for v in rem)

    noidungcauhoi = (
        "Xét tập hợp các số nguyên $x$ thỏa mãn điều kiện $-%s \\le x < %s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hãy viết dạng liệt kê một số phần tử đầu, phần tử cuối của tập hợp đó và tính xem có tất cả bao nhiêu số nguyên $x$ thỏa mãn điều kiện trên.\n"
        "\\item Bằng cách ghép các cặp số đối nhau, hãy tính tổng tất cả các số nguyên $x$ đó.\n"
        "\\end{enumEX}"
        % (m, n)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Các số nguyên $x$ thỏa mãn $-%s \\le x < %s$ là các số nguyên từ $-%s$ đến $%s$:\\\\"
        "$x \\in \\{-%s; -%s; \\dots; -1; 0; 1; \\dots; %s; %s\\}$.\\\\"
        "Số lượng các số nguyên âm là $%s$, số lượng các số nguyên dương là $%s$, cùng với số $0$.\\\\"
        "Vậy có tất cả $%s + 1 + %s = %s$ số nguyên $x$.\n"
        "\\item Khi tính tổng $S = (-%s) + (-%s) + \\dots + %s$, ta ghép từng cặp hai số đối nhau (%s): mỗi cặp có tổng bằng $0$.\\\\"
        "Phần còn dư chưa ghép cặp là: $%s$.\\\\"
        "Do đó tổng cần tìm là: $S = 0 + %s = %s$.\n"
        "\\end{enumEX}"
        % (m, n, m, top,
           m, m - 1, top - 1, top,
           m, top,
           m, top, count_x,
           m, m - 1, top, pair_desc,
           rem_str, rem_str, total)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
