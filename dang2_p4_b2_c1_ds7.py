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

def bt_dang2_p4_b2_c1_ds7(self):
    # Dạng 2: Tính hợp lý bằng cách biến đổi trung gian để tạo thừa số chung
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        p1 = random.choice([15, 17, 19, 21, 23])
        p2 = random.choice([3, 5, 7, 9])
        p3 = random.choice([6, 10])
        
        f1 = fmt_frac(frac(p1, 4))
        dec_mid = fmt_dec(Decimal(p2) / Decimal(40))
        mix_end = fmt_mixed(frac(-p3, 4))
        
        f2 = fmt_frac(frac(p2, 4))
        f3 = fmt_frac(frac(-p3, 4))
        
        sum_num = p1 - p2 - p3
        ans = frac(9, 20) * frac(sum_num, 4)
        
        noidungcauhoi = (
            "Tính một cách hợp lí giá trị của biểu thức:\\*\n"
            "$B = 0,45 \\cdot %s - 4,5 \\cdot %s + \\dfrac{9}{20} \\cdot \\left(%s\\right)$"
            % (f1, dec_mid, mix_end)
        )
        
        loigiai = (
            "Đưa các thừa số về cùng dạng số hữu tỉ $0,45 = \\dfrac{9}{20}$, ta biến đổi biểu thức như sau:\\*\n"
            "Nhận thấy $4,5 \\cdot %s = 0,45 \\cdot %s = 0,45 \\cdot %s$ và $%s = %s$.\\*\n"
            "Khi đó:\\*\n"
            "$\\begin{aligned}\n"
            "B &= 0,45 \\cdot %s - 0,45 \\cdot %s + 0,45 \\cdot \\left(%s\\right) \\\\*\n"
            "  &= 0,45 \\cdot \\left(%s - %s + %s\\right) \\\\*\n"
            "  &= \\dfrac{9}{20} \\cdot %s \\\\*\n"
            "  &= %s.\n"
            "\\end{aligned}$"
            % (dec_mid, fmt_dec(Decimal(p2)/Decimal(4)), f2, mix_end, f3,
               f1, f2, f3,
               f1, f2, f3,
               fmt_frac(frac(sum_num, 4)), fmt_frac(ans))
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang2_p4_b2_c1_ds7(None))
