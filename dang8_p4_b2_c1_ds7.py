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

def bt_dang8_p4_b2_c1_ds7(self):
    # Dạng 8: Tìm số hữu tỉ x bằng phương pháp đặt ẩn làm thừa số chung
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        p1 = random.choice([1, 2, 4])
        d1 = random.choice([2, 4, 6, 8])
        m1 = random.choice([1, 2])
        rhs_num = random.choice([-11, -13, -17, 11, 13])
        
        f1 = frac(p1, 3)
        f2 = frac(d1, 10)
        f3 = frac(5 + m1, 5)
        rhs = frac(rhs_num, 5)
        
        coeff = f1 - f2 + f3
        ans = rhs / coeff
        
        noidungcauhoi = (
            "Tìm số hữu tỉ $x$, biết:\\*\n"
            "$%sx - 0,%dx + 1\\dfrac{%d}{5}x = %s$"
            % (fmt_frac(f1), d1, m1, fmt_dec(Decimal(rhs_num) / Decimal(5)))
        )
        
        loigiai = (
            "Đổi các hệ số về dạng phân số tối giản: $0,%d = %s$, $1\\dfrac{%d}{5} = %s$ và $%s = %s$.\\*\n"
            "Đặt $x$ làm thừa số chung, ta có:\\*\n"
            "$\\begin{aligned}\n"
            "\\left(%s - %s + %s\\right)x &= %s \\\\*\n"
            "%sx &= %s \\\\*\n"
            "x &= %s : %s \\\\*\n"
            "x &= %s.\n"
            "\\end{aligned}$\\*\n"
            "Vậy $x = %s$."
            % (d1, fmt_frac(f2), m1, fmt_frac(f3), fmt_dec(Decimal(rhs_num)/Decimal(5)), fmt_frac(rhs),
               fmt_frac(f1), fmt_frac(f2), fmt_frac(f3), fmt_frac(rhs),
               fmt_frac(coeff), fmt_frac(rhs),
               fmt_frac(rhs), fmt_frac(coeff),
               fmt_frac(ans), fmt_frac(ans))
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang8_p4_b2_c1_ds7(None))
