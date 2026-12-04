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

def bt_dang1_p4_b2_c1_ds7(self):
    # Dạng 1: Tính hợp lý bằng kỹ thuật tách - ghép phân số cùng mẫu và khử số đối
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        m1 = random.choice([7, 9, 11, 13])
        m2 = random.choice([17, 19, 23])
        a1 = random.randint(1, m1 - 1)
        b1 = m1 - a1
        c1 = random.randint(1, m2 - 1)
        k1 = random.choice([1, 2, 3])
        k2 = k1 + random.choice([1, 2])
        d1 = random.choice([1, 2, 3])
        
        dec1 = fmt_dec(Decimal(str(k1)) + Decimal('0.75'))
        frac1 = fmt_frac(frac(a1, m1))
        mix1 = "%d\\dfrac{2}{5}" % d1
        frac2 = fmt_frac(frac(b1, m1))
        mix2 = "%d\\dfrac{3}{4}" % k2
        frac3 = fmt_frac(frac(c1, m2))
        
        mix1_dec = fmt_dec(Decimal(str(d1)) + Decimal('0.4'))
        mix2_dec = fmt_dec(Decimal(str(k2)) + Decimal('0.75'))
        
        diff_k = k1 - k2
        ans = diff_k + d1 + 1
        
        noidungcauhoi = (
            "Tính giá trị biểu thức sau một cách hợp lí:\\*\n"
            "$A = \\left(%s - %s + %s\\right) - \\left(0,4 - %s + %s\\right) + \\left(%s - 1,25\\right) - \\left(%s - 2,25\\right)$"
            % (dec1, frac1, mix1, frac2, mix2, frac3, frac3)
        )
        
        loigiai = (
            "Áp dụng quy tắc bỏ dấu ngoặc và tính chất giao hoán, kết hợp của phép cộng số hữu tỉ, ta có:\\*\n"
            "$\\begin{aligned}\n"
            "A &= %s - %s + %s - 0,4 + %s - %s + %s - 1,25 - %s + 2,25 \\\\*\n"
            "  &= (%s - %s) + \\left(-%s + %s\\right) + (%s - 0,4) + \\left(%s - %s\\right) + (-1,25 + 2,25) \\\\*\n"
            "  &= (%s) + 1 + %s + 0 + 1 \\\\*\n"
            "  &= %s.\n"
            "\\end{aligned}$"
            % (dec1, frac1, mix1_dec, frac2, mix2_dec, frac3, frac3,
               dec1, mix2_dec, frac1, frac2, mix1_dec, frac3, frac3,
               diff_k, d1, ans)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang1_p4_b2_c1_ds7(None))
