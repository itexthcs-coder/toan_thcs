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

def bt_dang14_p4_b1_c7_ds6(self):
    # Dạng 14: Lập luận chứng minh chuỗi bất đẳng thức và xét sự tồn tại số nguyên nằm giữa hai số thập phân âm
    ip = random.choice([5, 7, 8, 9])
    # A = -(ip*4 + 3)/4 = -(ip,75); B = -ip,62; C = -ip,45; D = -(ip*5 + 1)/5 = -ip,2
    nA = -(ip * 4 + 3)
    vA = nA * 25
    vB = -(ip * 100 + random.choice([58, 64]))
    vC = -(ip * 100 + random.choice([36, 42]))
    nD = -(ip * 5 + 1)
    vD = nD * 20

    sA, sB, sC, sD = _fmt_dec_int_p10(vA, 2), _fmt_dec_int_p10(vB, 2), _fmt_dec_int_p10(vC, 2), _fmt_dec_int_p10(vD, 2)

    noidungcauhoi = ('''Cho bốn số: $\\dfrac{%s}{4}$; $%s$; $%s$ và $\\dfrac{%s}{5}$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh rằng $\\dfrac{%s}{4} < %s < %s < \\dfrac{%s}{5}$.
\\item Có tồn tại số nguyên nào nằm giữa $\\dfrac{%s}{4}$ và $\\dfrac{%s}{5}$ hay không? Vì sao?
\\end{enumEX}''' % (nA, sB, sC, nD, nA, sB, sC, nD, nA, nD))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đổi các phân số sang số thập phân: $\\dfrac{%s}{4} = \\dfrac{%s}{100} = %s$ và $\\dfrac{%s}{5} = \\dfrac{%s}{10} = %s$.\\\\
Xét các số đối dương: $%s < %s < %s < %s$.\\\\
Đổi dấu và đảo chiều bất đẳng thức, ta được $%s < %s < %s < %s$, tức là $\\dfrac{%s}{4} < %s < %s < \\dfrac{%s}{5}$.
\\item Không tồn tại số nguyên nào nằm giữa $\\dfrac{%s}{4}$ và $\\dfrac{%s}{5}$.\\\\
Vì cả hai số đều nằm giữa hai số nguyên liên tiếp $-%s$ và $-%s$, cụ thể: $-%s < %s < %s < -%s$.
\\end{enumEX}''' % (
        nA, vA, sA, nD, vD // 10, sD,
        sD[1:], sC[1:], sB[1:], sA[1:],
        sA, sB, sC, sD, nA, sB, sC, nD,
        nA, nD, ip + 1, ip, ip + 1, sA, sD, ip
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
