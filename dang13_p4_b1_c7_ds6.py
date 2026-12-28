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

def bt_dang13_p4_b1_c7_ds6(self):
    # Dạng 13: Rút gọn ba phân số có tử âm và mẫu chứa thừa số 3 hoặc 7 rồi chuyển sang số thập phân để so sánh
    k1, k2, k3 = random.sample([3, 7, 9], 3)
    # P1 = -(n1*k1)/(5*k1), P2 = -(n2*k2)/(20*k2), P3 = -(n3*k3)/(25*k3)
    n1 = random.choice([2, 3, 4])
    n2 = random.choice([9, 11, 13, 17])
    n3 = random.choice([11, 12, 14, 16])
    v1_100, v2_100, v3_100 = -n1 * 20, -n2 * 5, -n3 * 4
    while len({v1_100, v2_100, v3_100}) < 3:
        n3 += 1
        v3_100 = -n3 * 4

    A_tex = '\\dfrac{-%s}{%s}' % (n1 * k1, 5 * k1)
    B_tex = '\\dfrac{-%s}{%s}' % (n2 * k2, 20 * k2)
    C_tex = '\\dfrac{-%s}{%s}' % (n3 * k3, 25 * k3)
    s1, s2, s3 = _fmt_dec_int_p10(v1_100, 2), _fmt_dec_int_p10(v2_100, 2), _fmt_dec_int_p10(v3_100, 2)

    ranked = sorted([(A_tex, s1, v1_100), (B_tex, s2, v2_100), (C_tex, s3, v3_100)], key=lambda x: x[2])

    noidungcauhoi = ('''Cho ba phân số $A = %s$; $B = %s$ và $C = %s$.
\\begin{enumEX}[a)]{1}
\\item Rút gọn từng phân số rồi viết dưới dạng phân số thập phân và số thập phân.
\\item So sánh ba phân số $A, B, C$ và sắp xếp chúng theo thứ tự từ bé đến lớn.
\\end{enumEX}''' % (A_tex, B_tex, C_tex))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Rút gọn và đổi sang số thập phân:\\\\
$A = %s = \\dfrac{-%s}{5} = \\dfrac{%s}{100} = %s$;\\\\
$B = %s = \\dfrac{-%s}{20} = \\dfrac{%s}{100} = %s$;\\\\
$C = %s = \\dfrac{-%s}{25} = \\dfrac{%s}{100} = %s$.
\\item Vì $%s < %s < %s$ nên $%s < %s < %s$.
\\end{enumEX}''' % (
        A_tex, n1, v1_100, s1,
        B_tex, n2, v2_100, s2,
        C_tex, n3, v3_100, s3,
        ranked[0][1], ranked[1][1], ranked[2][1],
        ranked[0][0], ranked[1][0], ranked[2][0]
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
