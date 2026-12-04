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

def bt_dang3_p4_b2_c1_ds7(self):
    # Dạng 3: Rút gọn biểu thức phân số tầng (liên phân số hữu hạn)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.randint(3, 6)
        b = random.randint(2, 4)
        c = random.randint(1, 3)
        d = random.randint(2, 4)
        q = random.choice([3, 4, 5])
        p = random.randint(1, q - 1)
            
        step1 = frac(d, 1) - frac(p, q)
        step2 = frac(1, 1) / step1
        step3 = frac(c, 1) + step2
        step4 = frac(b, 1) / step3
        ans = frac(a, 1) - step4
        
        noidungcauhoi = (
            "Tính giá trị của biểu thức phân số tầng sau:\\*\n"
            "$C = %d - \\dfrac{%d}{%d + \\dfrac{1}{%d - \\dfrac{%d}{%d}}}$"
            % (a, b, c, d, p, q)
        )
        
        loigiai = (
            "Thực hiện tính giá trị biểu thức theo thứ tự từ dưới lên trên:\\*\n"
            "- Ta có: $%d - \\dfrac{%d}{%d} = %s$.\\*\n"
            "- Suy ra: $\\dfrac{1}{%d - \\dfrac{%d}{%d}} = 1 : %s = %s$.\\*\n"
            "- Tiếp theo: $%d + %s = %s$.\\*\n"
            "- Do đó: $\\dfrac{%d}{%s} = %d : %s = %s$.\\*\n"
            "Vậy $C = %d - %s = %s$."
            % (d, p, q, fmt_frac(step1),
               d, p, q, fmt_frac(step1), fmt_frac(step2),
               c, fmt_frac(step2), fmt_frac(step3),
               b, fmt_frac(step3), b, fmt_frac(step3), fmt_frac(step4),
               a, fmt_frac(step4), fmt_frac(ans))
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang3_p4_b2_c1_ds7(None))
