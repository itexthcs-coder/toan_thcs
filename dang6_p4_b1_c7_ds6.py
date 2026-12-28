# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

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
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _fmt_mixed(f):
    f = Fraction(f)
    q = f.numerator // f.denominator
    r = f.numerator % f.denominator
    if r == 0:
        return str(q)
    return '%s\\dfrac{%s}{%s}' % (q, r, f.denominator)

def _fmt_dec_int_p10(num, pow10):
    sign = '-' if num < 0 else ''
    a = abs(num)
    d = 10 ** pow10
    ip = a // d
    fp = a % d
    if fp == 0:
        return '%s%s' % (sign, ip)
    fp_str = str(fp).zfill(pow10).rstrip('0')
    if not fp_str:
        return '%s%s' % (sign, ip)
    return '%s%s,%s' % (sign, ip, fp_str)

def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang6_p4_b1_c7_ds6(self):
    # Dạng 6: Trình bày quy trình so sánh hai cặp số thập phân âm khác độ dài phần thập phân
    ip1 = random.choice([8, 10, 14])
    d1_a = random.choice([1, 2, 3])
    d1_b = d1_a + random.choice([1, 2])
    tail1 = random.choice([45, 68, 72])
    # A1 = -ip1,d1_a_tail1 (3 dec), B1 = -ip1,d1_b (1 dec -> B1_pad = -ip1,d1_b 00)
    sA1 = '-%s,%s%s' % (ip1, d1_a, tail1)
    sB1 = '-%s,%s' % (ip1, d1_b)
    sB1_pad = '%s,%s00' % (ip1, d1_b)

    ip2 = random.choice([3, 5, 7])
    d2_a = random.choice([4, 5, 6])
    d2_b = random.choice([7, 8, 9])
    # A2 = -ip2,d2_a 9 -> B2 = -ip2,d2_a -> A2 < B2
    sA2 = '-%s,%s%s' % (ip2, d2_a, d2_b)
    sB2 = '-%s,%s' % (ip2, d2_a)
    sB2_pad = '%s,%s0' % (ip2, d2_a)

    noidungcauhoi = ('''So sánh các cặp số thập phân âm sau (trình bày rõ bước xét hai số đối dương và bổ sung chữ số $0$ nếu cần):
\\begin{enumEX}[a)]{1}
\\item $%s$ và $%s$.
\\item $%s$ và $%s$.
\\end{enumEX}''' % (sA1, sB1, sA2, sB2))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Xét hai số đối dương là $%s$ và $%s = %s$.\\\\
So sánh từng hàng từ trái sang phải, tại hàng phần mười có $%s < %s$ nên $%s < %s$.\\\\
Áp dụng quy tắc so sánh hai số thập phân âm, ta được $%s > %s$.
\\item Xét hai số đối dương là $%s$ và $%s = %s$.\\\\
So sánh tại hàng phần trăm có $%s > 0$ nên $%s > %s$.\\\\
Do đó $%s < %s$.
\\end{enumEX}''' % (
        sA1[1:], sB1[1:], sB1_pad, d1_a, d1_b, sA1[1:], sB1_pad, sA1, sB1,
        sA2[1:], sB2[1:], sB2_pad, d2_b, sA2[1:], sB2_pad, sA2, sB2
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
