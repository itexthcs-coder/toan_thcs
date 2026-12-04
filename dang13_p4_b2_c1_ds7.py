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

def bt_dang13_p4_b2_c1_ds7(self):
    # Dạng 13: Bài toán tìm số hữu tỉ khi biết quan hệ tổng – thương (tỉ số)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([3, 4, 6, 7, 8, 9])
        b_val = -5 * k
        a_val = k
        factor = Decimal('0.9')
        a_dec = Decimal(a_val) * factor
        b_dec = Decimal(b_val) * factor
        S_dec = a_dec + b_dec
        
        noidungcauhoi = (
            "Tổng của hai số hữu tỉ bằng $%s$. Nếu lấy số thứ nhất chia cho số thứ hai thì được thương là $-0,2$. Tìm hai số hữu tỉ đó."
            % fmt_dec(S_dec)
        )
        
        loigiai = (
            "Gọi hai số hữu tỉ cần tìm là $a$ và $b$ ($b \\neq 0$).\\*\n"
            "Vì thương của số thứ nhất và số thứ hai bằng $-0,2 = -\\dfrac{1}{5}$ nên $a = -\\dfrac{1}{5}b$.\\*\n"
            "Thay $a = -\\dfrac{1}{5}b$ vào điều kiện tổng hai số bằng $%s$, ta được:\\*\n"
            "$-\\dfrac{1}{5}b + b = %s \\Rightarrow \\dfrac{4}{5}b = %s \\Rightarrow b = %s : 0,8 = %s$.\\*\n"
            "Từ đó suy ra: $a = -\\dfrac{1}{5} \\cdot (%s) = %s$.\\*\n"
            "Vậy hai số hữu tỉ cần tìm là $%s$ và $%s$."
            % (fmt_dec(S_dec), fmt_dec(S_dec), fmt_dec(S_dec), fmt_dec(S_dec), fmt_dec(b_dec),
               fmt_dec(b_dec), fmt_dec(a_dec),
               fmt_dec(a_dec), fmt_dec(b_dec))
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang13_p4_b2_c1_ds7(None))
