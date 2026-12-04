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

def bt_dang5_p4_b2_c1_ds7(self):
    # Dạng 5: Tính tích dãy số hữu tỉ viết theo quy luật triệt tiêu chéo
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        m_start = random.choice([3, 4, 5, 6])
        m_end = random.choice([20, 24, 25, 30])
        
        ans = frac(m_start - 1, m_end)
        
        noidungcauhoi = (
            "Tính giá trị của tích các số hữu tỉ sau:\\*\n"
            "$E = \\left(1 - \\dfrac{1}{%d}\\right) \\cdot \\left(1 - \\dfrac{1}{%d}\\right) \\cdot \\left(1 - \\dfrac{1}{%d}\\right) \\cdots \\left(1 - \\dfrac{1}{%d}\\right)$"
            % (m_start, m_start + 1, m_start + 2, m_end)
        )
        
        loigiai = (
            "Biến đổi từng thừa số trong ngoặc về dạng phân số tối giản:\\*\n"
            "$\\begin{aligned}\n"
            "E &= \\dfrac{%d}{%d} \\cdot \\dfrac{%d}{%d} \\cdot \\dfrac{%d}{%d} \\cdots \\dfrac{%d}{%d} \\\\*\n"
            "  &= \\dfrac{%d \\cdot %d \\cdot %d \\cdots %d}{%d \\cdot %d \\cdot %d \\cdots %d} \\\\*\n"
            "  &= %s.\n"
            "\\end{aligned}$"
            % (m_start - 1, m_start, m_start, m_start + 1, m_start + 1, m_start + 2, m_end - 1, m_end,
               m_start - 1, m_start, m_start + 1, m_end - 1, m_start, m_start + 1, m_start + 2, m_end,
               fmt_frac(ans))
        )

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

if __name__ == "__main__":
    print(bt_dang5_p4_b2_c1_ds7(None))
