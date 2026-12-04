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

def bt_dang4_p4_b2_c1_ds7(self):
    # Dạng 4: Tính tổng dãy phân số viết theo quy luật (tách hiệu hai phân số)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([2, 3, 4])
        start = random.choice([1, 2, 3])
        n_terms = random.choice([5, 6, 7])
        
        terms_str = []
        pairs_str = []
        for i in range(n_terms):
            u = start + i * k
            v = u + k
            terms_str.append("\\dfrac{%d}{%d \\cdot %d}" % (k, u, v))
            pairs_str.append("\\left(\\dfrac{1}{%d} - \\dfrac{1}{%d}\\right)" % (u, v))
            
        last_v = start + n_terms * k
        ans = frac(1, start) - frac(1, last_v)
        
        noidungcauhoi = (
            "Tính nhanh giá trị của tổng sau:\\*\n"
            "$D = %s$"
            % (" + ".join(terms_str))
        )
        
        loigiai = (
            "Áp dụng công thức tách phân số $\\dfrac{%d}{n(n + %d)} = \\dfrac{1}{n} - \\dfrac{1}{n + %d}$, ta viết lại tổng $D$ như sau:\\*\n"
            "$\\begin{aligned}\n"
            "D &= %s \\\\*\n"
            "  &= \\dfrac{1}{%d} - \\dfrac{1}{%d} \\\\*\n"
            "  &= %s.\n"
            "\\end{aligned}$"
            % (k, k, k, " + ".join(pairs_str), start, last_v, fmt_frac(ans))
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang4_p4_b2_c1_ds7(None))
