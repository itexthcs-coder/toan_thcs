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

def bt_dang6_p4_b2_c1_ds7(self):
    # Dạng 6: Tính giá trị biểu thức nhờ triệt tiêu tử số với mẫu số
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        p = random.choice([3, 5, 7])
        q = random.choice([11, 13, 17])
        if p == q:
            q = 19
        m1 = random.choice([7, 11, 13])
        m2 = random.choice([17, 19, 23])
        
        num_dec1 = fmt_dec(Decimal(p) / Decimal(4))
        num_dec2 = fmt_dec(Decimal(p) / Decimal(5))
        den_dec1 = fmt_dec(Decimal(q) / Decimal(4))
        den_dec2 = fmt_dec(Decimal(q) / Decimal(5))
        
        ans = frac(p, q)
        
        noidungcauhoi = (
            "Tính giá trị của biểu thức sau một cách hợp lí:\\*\n"
            "$F = \\dfrac{%s - %s + \\dfrac{%d}{%d} + \\dfrac{%d}{%d}}{%s - %s + \\dfrac{%d}{%d} + \\dfrac{%d}{%d}}$"
            % (num_dec1, num_dec2, p, m1, p, m2,
               den_dec1, den_dec2, q, m1, q, m2)
        )
        
        loigiai = (
            "Đổi các số thập phân ra phân số: $%s = \\dfrac{%d}{4}$; $%s = \\dfrac{%d}{5}$; $%s = \\dfrac{%d}{4}$; $%s = \\dfrac{%d}{5}$.\\*\n"
            "Đặt thừa số chung ở cả tử số và mẫu số, ta được:\\*\n"
            "$\\begin{aligned}\n"
            "F &= \\dfrac{\\dfrac{%d}{4} - \\dfrac{%d}{5} + \\dfrac{%d}{%d} + \\dfrac{%d}{%d}}{\\dfrac{%d}{4} - \\dfrac{%d}{5} + \\dfrac{%d}{%d} + \\dfrac{%d}{%d}} \\\\*\n"
            "  &= \\dfrac{%d \\cdot \\left(\\dfrac{1}{4} - \\dfrac{1}{5} + \\dfrac{1}{%d} + \\dfrac{1}{%d}\\right)}{%d \\cdot \\left(\\dfrac{1}{4} - \\dfrac{1}{5} + \\dfrac{1}{%d} + \\dfrac{1}{%d}\\right)} \\\\*\n"
            "  &= %s.\n"
            "\\end{aligned}$"
            % (num_dec1, p, num_dec2, p, den_dec1, q, den_dec2, q,
               p, p, p, m1, p, m2, q, q, q, m1, q, m2,
               p, m1, m2, q, m1, m2,
               fmt_frac(ans))
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang6_p4_b2_c1_ds7(None))
