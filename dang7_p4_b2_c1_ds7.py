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

def bt_dang7_p4_b2_c1_ds7(self):
    # Dạng 7: Tìm số hữu tỉ x trong phương trình chứa nhiều tầng ngoặc
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a_num = random.choice([9, 11, 13, 15])
        c_num = random.choice([5, 7, 9])
        b_num = random.choice([1, 3, 5])
        d_num = random.choice([3, 5, 7])
        
        a_dec = fmt_dec(Decimal(a_num) / Decimal(2))
        c_dec = fmt_dec(Decimal(c_num) / Decimal(4))
        b_fr = fmt_frac(frac(b_num, 4))
        d_mix = fmt_mixed(frac(d_num, 2))
        d_fr = fmt_frac(frac(d_num, 2))
        
        rhs1 = frac(a_num, 2) - frac(c_num, 4)
        rhs2 = frac(b_num, 4) - rhs1
        ans = rhs2 + frac(d_num, 2)
        
        noidungcauhoi = (
            "Tìm số hữu tỉ $x$, biết:\\*\n"
            "$%s - \\left[%s - \\left(x - %s\\right)\\right] = %s$"
            % (a_dec, b_fr, d_mix, c_dec)
        )
        
        loigiai = (
            "Ta thực hiện tìm $x$ theo các bước sau:\\*\n"
            "$\\begin{aligned}\n"
            "%s - \\left[%s - \\left(x - %s\\right)\\right] &= %s \\\\*\n"
            "%s - \\left(x - %s\\right) &= %s - %s \\\\*\n"
            "%s - \\left(x - %s\\right) &= %s \\\\*\n"
            "x - %s &= %s - %s \\\\*\n"
            "x - %s &= %s \\\\*\n"
            "x &= %s + %s \\\\*\n"
            "x &= %s.\n"
            "\\end{aligned}$\\*\n"
            "Vậy $x = %s$."
            % (a_dec, b_fr, d_mix, c_dec,
               b_fr, d_fr, a_dec, c_dec,
               b_fr, d_fr, fmt_frac(rhs1),
               d_fr, b_fr, fmt_frac(rhs1),
               d_fr, fmt_frac(rhs2),
               fmt_frac(rhs2), d_fr,
               fmt_frac(ans), fmt_frac(ans))
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang7_p4_b2_c1_ds7(None))
