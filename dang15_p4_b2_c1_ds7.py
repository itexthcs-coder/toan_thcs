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

def bt_dang15_p4_b2_c1_ds7(self):
    # Dạng 15: Thiết lập đẳng thức đúng từ bộ số hữu tỉ và phép toán cho trước (Tư duy ngược)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([1, 2, 3])
        n1 = -6 * k
        n2 = frac(3 * k, 2)
        n4 = Decimal(3 * k) / Decimal(2)
        val2 = 16 - 6 * k
        
        noidungcauhoi = (
            "Cho bốn số hữu tỉ: $%d$; $%s$; $-0,25$; $%s$. Hãy dùng mỗi số đúng một lần cùng với các dấu phép tính ($+, -, \\cdot, :$) và dấu ngoặc để lập thành:\\*\n"
            "a) Một biểu thức có giá trị bằng $12$.\\*\n"
            "b) Một biểu thức có giá trị bằng $%d$."
            % (n1, fmt_frac(n2), fmt_dec(n4), val2)
        )
        
        loigiai = (
            "Ta có thể thiết lập các biểu thức thỏa mãn yêu cầu đề bài như sau:\\*\n"
            "a) Biểu thức có giá trị bằng $12$:\\*\n"
            "$\\left[(%d) + %s\\right] : \\left(-0,25 \\cdot %s\\right) = (%s) : (%s) = 12$.\\*\n"
            "b) Biểu thức có giá trị bằng $%d$:\\*\n"
            "$\\left[(%d) : %s + %s\\right] : (-0,25) = (-4 + %s) : (-0,25) = (%s) : (-0,25) = %d$."
            % (n1, fmt_dec(n4), fmt_frac(n2), fmt_dec(Decimal(n1) + n4), fmt_dec(Decimal('-0.375') * Decimal(k)),
               val2,
               n1, fmt_frac(n2), fmt_dec(n4), fmt_dec(n4), fmt_dec(Decimal(-4) + n4), val2)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang15_p4_b2_c1_ds7(None))
