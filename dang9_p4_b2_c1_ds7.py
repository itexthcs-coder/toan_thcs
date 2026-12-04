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

def bt_dang9_p4_b2_c1_ds7(self):
    # Dạng 9: Tìm x từ đẳng thức dạng tích bằng 0 với các thừa số hữu tỉ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.choice([5, 7, 11])
        b = random.choice([3, 4, 5, 6])
        
        x1 = frac(a, 6) / frac(5, 4)
        x2 = frac(-b, 7) / frac(3, 5)
        
        noidungcauhoi = (
            "Tìm tất cả các số hữu tỉ $x$ thỏa mãn đẳng thức:\\*\n"
            "$\\left(1,25x - \\dfrac{%d}{6}\\right) \\cdot \\left(\\dfrac{%d}{7} + 0,6x\\right) = 0$"
            % (a, b)
        )
        
        loigiai = (
            "Tích của hai số hữu tỉ bằng $0$ khi và chỉ khi có ít nhất một thừa số bằng $0$. Ta xét hai trường hợp:\\*\n"
            "- Trường hợp 1: $1,25x - \\dfrac{%d}{6} = 0 \\Rightarrow \\dfrac{5}{4}x = \\dfrac{%d}{6} \\Rightarrow x = \\dfrac{%d}{6} : \\dfrac{5}{4} = \\dfrac{%d}{6} \\cdot \\dfrac{4}{5} = %s$.\\*\n"
            "- Trường hợp 2: $\\dfrac{%d}{7} + 0,6x = 0 \\Rightarrow \\dfrac{3}{5}x = -\\dfrac{%d}{7} \\Rightarrow x = -\\dfrac{%d}{7} : \\dfrac{3}{5} = -\\dfrac{%d}{7} \\cdot \\dfrac{5}{3} = %s$.\\*\n"
            "Vậy $x \\in \\left\\{%s; %s\\right\\}$."
            % (a, a, a, a, fmt_frac(x1),
               b, b, b, b, fmt_frac(x2),
               fmt_frac(x1), fmt_frac(x2))
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang9_p4_b2_c1_ds7(None))
