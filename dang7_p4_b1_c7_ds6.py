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

def bt_dang7_p4_b1_c7_ds6(self):
    # Dạng 7: Đổi phân số và sắp xếp dãy 6 số (âm, 0, dương) theo cả hai chiều
    ip = random.choice([4, 6, 8, 9])
    v1_100 = -(ip * 100 + random.choice([82, 91]))  # smallest (e.g. -6,91)
    v2_20 = -(ip * 20 + random.choice([12, 14]))     # -> -(ip.6 or ip.7)
    v2_100 = v2_20 * 5
    # Wait make sure v2_20 is odd so fraction has denominator 20 (or coprime)
    v2_20 = -(ip * 20 + random.choice([11, 13]))     # -> -(ip.55 or ip.65)
    v2_100 = v2_20 * 5
    v3_1000 = -(ip * 1000 + random.choice([215, 345])) # -> -ip.215
    v4_10 = -random.choice([4, 7, 9])                  # -> -0.7
    v5_0 = 0
    v6_25 = random.choice([7, 9, 13])                  # /25 -> +0.28..0.52

    s1 = _fmt_dec_int_p10(v1_100, 2)
    s2 = _fmt_dec_int_p10(v2_100, 2)
    s3 = _fmt_dec_int_p10(v3_1000, 3)
    s4 = _fmt_dec_int_p10(v4_10, 1)
    s6 = _fmt_dec_int_p10(v6_25 * 4, 2)

    f2_tex = '\\dfrac{%s}{20}' % v2_20
    f3_tex = '\\dfrac{%s}{1\\,000}' % v3_1000
    f6_tex = '\\dfrac{%s}{25}' % v6_25
    items = [s1, f2_tex, f3_tex, s4, '0', f6_tex]
    random.shuffle(items)

    noidungcauhoi = ('''Cho sáu số sau: $%s$.
\\begin{enumEX}[a)]{1}
\\item Đổi các phân số có mặt trong dãy sang số thập phân.
\\item Sắp xếp sáu số đã cho theo thứ tự từ bé đến lớn và từ lớn đến bé.
\\end{enumEX}''' % ('$; $'.join(items)))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Ta đổi các phân số sang số thập phân:\\\\
$%s = \\dfrac{%s}{100} = %s$;\\quad $%s = %s$;\\quad $%s = \\dfrac{%s}{100} = %s$.
\\item So sánh các số âm, số $0$ và số dương ta có: $%s < %s < %s < %s < 0 < %s$.\\\\
Thứ tự từ bé đến lớn: $%s;\\;%s;\\;%s;\\;%s;\\;0;\\;%s$.\\\\
Thứ tự từ lớn đến bé: $%s;\\;0;\\;%s;\\;%s;\\;%s;\\;%s$.
\\end{enumEX}''' % (
        f2_tex, v2_100, s2, f3_tex, s3, f6_tex, v6_25 * 4, s6,
        s1, s2, s3, s4, s6,
        s1, f2_tex, f3_tex, s4, f6_tex,
        f6_tex, s4, f3_tex, f2_tex, s1
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
