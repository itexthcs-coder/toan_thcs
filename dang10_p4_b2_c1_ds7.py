# -*- coding: utf-8 -*-
"""
Created on Fri Dec 04 2026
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
from fractions import Fraction as frac
from random import randint, choice, shuffle
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def fmt_dec(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
    elif isinstance(val, float):
        s = format(Decimal(str(val)).normalize(), 'f')
    else:
        s = str(val)
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def fmt_frac(f):
    f = frac(f)
    if f.denominator == 1:
        return str(f.numerator)
    if f.numerator < 0:
        return "\\dfrac{-%d}{%d}" % (-f.numerator, f.denominator)
    return "\\dfrac{%d}{%d}" % (f.numerator, f.denominator)

def fmt_mixed(f):
    f = frac(f)
    sign = "-" if f < 0 else ""
    af = abs(f)
    q = af.numerator // af.denominator
    r = af.numerator % af.denominator
    if q == 0:
        return fmt_frac(f)
    if r == 0:
        return "%s%d" % (sign, q)
    return "%s%d\\dfrac{%d}{%d}" % (sign, q, r, af.denominator)

def bt_dang10_p4_b2_c1_ds7(self):
    # Dạng 10: Tìm x dựa vào tính chất phân số bằng nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        m = random.choice([3, 4, 5])
        n = random.choice([2, 3, 5])
        if m == n:
            n = 7
        a_num = random.choice([3, 5, 7])
        b_num = random.choice([3, 5, 9])
        
        a_dec = fmt_dec(Decimal(a_num) / Decimal(2))
        b_dec = fmt_dec(Decimal(b_num) / Decimal(4))
        
        lhs_c = n - 2 * m
        rhs_val = frac(m * b_num, 4) + frac(n * a_num, 2)
        ans = rhs_val / lhs_c
        
        noidungcauhoi = (
            "Tìm số hữu tỉ $x$, biết:\\*\n"
            "$\\dfrac{x - %s}{%d} = \\dfrac{2x + %s}{%d}$"
            % (a_dec, m, b_dec, n)
        )
        
        loigiai = (
            "Áp dụng tính chất hai phân số bằng nhau $\\dfrac{A}{B} = \\dfrac{C}{D} \\Rightarrow A \\cdot D = B \\cdot C$, ta có:\\*\n"
            "$\\begin{aligned}\n"
            "%d \\cdot (x - %s) &= %d \\cdot (2x + %s) \\\\*\n"
            "%dx - %s &= %dx + %s \\\\*\n"
            "%dx - %dx &= %s + %s \\\\*\n"
            "%dx &= %s \\\\*\n"
            "x &= %s : (%d) \\\\*\n"
            "x &= %s.\n"
            "\\end{aligned}$\\*\n"
            "Vậy $x = %s$."
            % (n, a_dec, m, b_dec,
               n, fmt_dec(Decimal(n * a_num) / Decimal(2)), 2 * m, fmt_dec(Decimal(m * b_num) / Decimal(4)),
               n, 2 * m, fmt_dec(Decimal(m * b_num) / Decimal(4)), fmt_dec(Decimal(n * a_num) / Decimal(2)),
               lhs_c, fmt_frac(rhs_val),
               fmt_frac(rhs_val), lhs_c,
               fmt_frac(ans), fmt_frac(ans))
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang10_p4_b2_c1_ds7(None))
