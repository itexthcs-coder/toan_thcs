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

def bt_dang2_p4_b1_c7_ds6(self):
    # Dạng 2: Chuyển đổi hai chiều giữa phân số thập phân và số thập phân, đồng thời tìm số đối
    a1 = random.choice([29, 37, 43])
    a2 = -random.choice([34, 48, 76])
    a3 = -random.choice([105, 245, 318])
    a4 = -random.choice([9, 27, 64])
    s1, s2, s3, s4 = _fmt_dec_int_p10(a1, 1), _fmt_dec_int_p10(a2, 1), _fmt_dec_int_p10(a3, 2), _fmt_dec_int_p10(a4, 3)

    b1 = -random.choice([18, 24, 56])     # /10
    b2 = -random.choice([205, 314, 428])  # /100
    b3 = -random.choice([7, 19, 108])     # /1000
    b4 = random.choice([45, 82, 125])     # /100
    sb1, sb2, sb3, sb4 = _fmt_dec_int_p10(b1, 1), _fmt_dec_int_p10(b2, 2), _fmt_dec_int_p10(b3, 3), _fmt_dec_int_p10(b4, 2)

    noidungcauhoi = ('''Thực hiện các yêu cầu sau:
\\begin{enumEX}[a)]{1}
\\item Viết các phân số thập phân sau dưới dạng số thập phân rồi tìm số đối của mỗi số vừa viết: $\\dfrac{%s}{10}$; $\\dfrac{%s}{10}$; $\\dfrac{%s}{100}$; $\\dfrac{%s}{1\\,000}$.
\\item Viết các số thập phân sau dưới dạng phân số thập phân: $%s$; $%s$; $%s$; $%s$.
\\end{enumEX}''' % (a1, a2, a3, a4, sb1, sb2, sb3, sb4))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đổi sang số thập phân và tìm số đối:\\\\
$\\dfrac{%s}{10} = %s$, số đối là $-%s$;\\\\
$\\dfrac{%s}{10} = %s$, số đối là $%s$;\\\\
$\\dfrac{%s}{100} = %s$, số đối là $%s$;\\\\
$\\dfrac{%s}{1\\,000} = %s$, số đối là $%s$.
\\item Đổi sang phân số thập phân:\\\\
$%s = \\dfrac{%s}{10}$;\\quad $%s = \\dfrac{%s}{100}$;\\quad $%s = \\dfrac{%s}{1\\,000}$;\\quad $%s = \\dfrac{%s}{100}$.
\\end{enumEX}''' % (
        a1, s1, s1,
        a2, s2, s2[1:],
        a3, s3, s3[1:],
        a4, s4, s4[1:],
        sb1, b1, sb2, b2, sb3, b3, sb4, b4
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
