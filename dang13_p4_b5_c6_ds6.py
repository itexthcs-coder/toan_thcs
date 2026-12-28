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
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _fmt_mixed(f):
    f = Fraction(f)
    q = f.numerator // f.denominator
    r = f.numerator % f.denominator
    if r == 0:
        return str(q)
    return '%s\\dfrac{%s}{%s}' % (q, r, f.denominator)

def bt_dang13_p4_b5_c6_ds6(self):
    # Dạng 13: Tìm số nguyên x thỏa mãn bất đẳng thức hai bài toán phân số và lọc bội số
    while True:
        f1 = Fraction(random.choice([2, 3, 4]), random.choice([5, 7]))
        M1 = random.choice([-18, -14, -12, -9])
        L = M1 * f1
        f2 = Fraction(random.choice([2, 3]), random.choice([5, 7]))
        M2 = random.choice([3, 4, 5])
        R = Fraction(M2) / f2
        if L.denominator > 1 and R.denominator > 1:
            ints = [k for k in range(math.floor(L) + 1, math.floor(R) + 1) if L < k <= R]
            div_k = random.choice([2, 3])
            mults = [k for k in ints if k % div_k == 0]
            if 5 <= len(ints) <= 10 and len(mults) >= 2:
                break

    ints_str = ',\\;'.join(str(k) for k in ints)
    mults_str = ',\\;'.join(str(k) for k in mults)

    noidungcauhoi = ('''Cho bất đẳng thức $%s < x \\le B$, trong đó $A$ là giá trị $%s$ của $%s$ và $B$ là số có $%s$ của nó bằng $%s$ (với $x \\in \\mathbb{Z}$).
\\begin{enumEX}[a)]{1}
\\item Tính $A$ và $B$, rồi tìm tất cả các số nguyên $x$ thỏa mãn bất đẳng thức $A < x \\le B$.
\\item Trong các số nguyên $x$ tìm được, hãy liệt kê các số chia hết cho $%s$ và tính tổng của chúng.
\\end{enumEX}''' % (
        'A', fmt_num(f1), M1, fmt_num(f2), M2, div_k
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Ta có: $A = (%s) \\cdot %s = %s$ và $B = %s : %s = %s$.\\\\
Suy ra $%s < x \\le %s$. Vì $x \\in \\mathbb{Z}$ nên $x \\in \\{%s\\}$.
\\item Các số nguyên $x$ chia hết cho $%s$ trong tập trên là $%s$.\\\\
Tổng của các số chia hết cho $%s$ là $%s$.
\\end{enumEX}''' % (
        M1, fmt_num(f1), fmt_num(L), M2, fmt_num(f2), fmt_num(R),
        fmt_num(L), fmt_num(R), ints_str,
        div_k, mults_str, div_k, sum(mults)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
