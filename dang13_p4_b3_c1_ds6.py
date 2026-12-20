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
def bt_dang13_p4_b3_c1_ds6(self):
    A = random.randint(105, 185)
    if A % 2 == 0:
        A += 1
    # A is odd -> even numbers in (A, B): A+1, A+3, ..., A+11 (6 even numbers if B = A + 13)
    B = A + random.choice([11, 13, 15])
    cnt_strict = B - A - 1
    cnt_incl = B - A + 1
    evens = [x for x in range(A + 1, B) if x % 2 == 0]
    evens_str = "; ".join(str(v) for v in evens)
    sum_evens = sum(evens)

    noidungcauhoi = (
        """Cho hai số tự nhiên $A = %s$ và $B = %s$.
\\begin{enumEX}[a)]{1}
\\item Có bao nhiêu số tự nhiên $x$ thỏa mãn $A < x < B$? Có bao nhiêu số tự nhiên $y$ thỏa mãn $A \\le y \\le B$?
\\item Liệt kê tất cả các số chẵn nằm giữa $A$ và $B$, rồi tính tổng của các số chẵn đó một cách hợp lí.
\\end{enumEX}"""
        % (str(A), str(B))
    )

    pairs_desc = []
    half = len(evens) // 2
    for i in range(half):
        pairs_desc.append("(%s + %s)" % (str(evens[i]), str(evens[-1 - i])))
    if len(evens) % 2 == 1:
        pairs_desc.append(str(evens[half]))
    pair_expr = " + ".join(pairs_desc)
    pair_sum = evens[0] + evens[-1]
    if len(evens) % 2 == 0:
        calc_line = "%s = %s \\cdot %s = %s" % (pair_expr, str(pair_sum), str(half), str(sum_evens))
    else:
        calc_line = "%s = %s \\cdot %s + %s = %s" % (pair_expr, str(pair_sum), str(half), str(evens[half]), str(sum_evens))

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Các số tự nhiên $x$ thỏa mãn $%s < x < %s$ là các số từ $%s$ đến $%s$, nên số lượng số tự nhiên là:\\
$%s - %s + 1 = %s$ (hoặc $%s - %s - 1 = %s$ số).\\
Các số tự nhiên $y$ thỏa mãn $%s \\le y \\le %s$ bao gồm thêm hai đầu mút $%s$ và $%s$, nên số lượng là:\\
$%s - %s + 1 = %s$ (số).
\\item Các số chẵn nằm giữa $%s$ và $%s$ là: $%s$ (có $%s$ số).\\
Tính tổng bằng cách ghép cặp đầu và cuối:\\
$S = %s$.
\\end{enumEX}"""
        % (
            str(A), str(B), str(A + 1), str(B - 1),
            str(B - 1), str(A + 1), str(cnt_strict), str(B), str(A), str(cnt_strict),
            str(A), str(B), str(A), str(B),
            str(B), str(A), str(cnt_incl),
            str(A), str(B), evens_str, str(len(evens)),
            calc_line,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
