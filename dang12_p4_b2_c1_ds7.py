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

def bt_dang12_p4_b2_c1_ds7(self):
    # Dạng 12: Tìm giá trị nguyên của biến để biểu thức hữu tỉ nhận giá trị nguyên
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.choice([2, 3, 4])
        r = random.choice([6, 8, 10])
        b = r - a
        
        divs = sorted([d for d in range(-r, r + 1) if d != 0 and r % d == 0])
        ns = sorted([d - 1 for d in divs])
        
        noidungcauhoi = (
            "Tìm tất cả các số nguyên $n$ để biểu thức $M = \\dfrac{%dn - %d}{n + 1}$ có giá trị là một số nguyên."
            % (a, b)
        )
        
        loigiai = (
            "Điều kiện xác định: $n \\neq -1$.\\*\n"
            "Ta tách phần nguyên của biểu thức $M$ như sau:\\*\n"
            "$M = \\dfrac{%d(n + 1) - %d}{n + 1} = %d - \\dfrac{%d}{n + 1}$.\\*\n"
            "Để $M$ nhận giá trị nguyên thì $\\dfrac{%d}{n + 1}$ phải là số nguyên, suy ra $(n + 1)$ là ước của $%d$.\\*\n"
            "Ta có $\\text{Ư}(%d) = \\{%s\\}$.\\*\n"
            "Lần lượt cho $n + 1$ nhận các giá trị trên, ta tìm được $n \\in \\{%s\\}$ (đều thỏa mãn $n \\neq -1$).\\*\n"
            "Vậy $n \\in \\{%s\\}$."
            % (a, r, a, r, r, r,
               r, "; ".join(str(d) for d in divs),
               "; ".join(str(v) for v in ns),
               "; ".join(str(v) for v in ns))
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang12_p4_b2_c1_ds7(None))
