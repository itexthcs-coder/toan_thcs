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

def bt_dang14_p4_b2_c1_ds7(self):
    # Dạng 14: So sánh hai biểu thức hữu tỉ thông qua biểu thức trung gian
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([3, 4, 5])
        m1, m2, m3, m4 = 4*k, 4*k + 1, 4*k + 2, 4*k + 3
        m_bound = 4*k + 4
        
        noidungcauhoi = (
            "Không quy đồng mẫu số, hãy so sánh hai số hữu tỉ sau:\\*\n"
            "$P = \\dfrac{-1}{%d} + \\dfrac{-1}{%d} + \\dfrac{-1}{%d} + \\dfrac{-1}{%d}$ và $Q = -\\dfrac{1}{%d}$."
            % (m1, m2, m3, m4, k)
        )
        
        loigiai = (
            "Vì $%d < %d < %d < %d < %d$ nên với các phân số âm cùng tử số $-1$, ta có:\\*\n"
            "$\\dfrac{-1}{%d} > \\dfrac{-1}{%d}$; $\\quad \\dfrac{-1}{%d} > \\dfrac{-1}{%d}$; $\\quad \\dfrac{-1}{%d} > \\dfrac{-1}{%d}$; $\\quad \\dfrac{-1}{%d} > \\dfrac{-1}{%d}$.\\*\n"
            "Cộng từng vế bốn bất đẳng thức trên, ta được:\\*\n"
            "$P > \\dfrac{-1}{%d} \\cdot 4 = -\\dfrac{4}{%d} = -\\dfrac{1}{%d}$.\\*\n"
            "Mặt khác, vì $%d > %d$ nên $-\\dfrac{1}{%d} > -\\dfrac{1}{%d} = Q$.\\*\n"
            "Theo tính chất bắc cầu, suy ra $P > Q$."
            % (m1, m2, m3, m4, m_bound,
               m1, m_bound, m2, m_bound, m3, m_bound, m4, m_bound,
               m_bound, m_bound, k + 1,
               k + 1, k, k + 1, k)
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang14_p4_b2_c1_ds7(None))
