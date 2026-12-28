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

def bt_dang3_p4_b1_c7_ds6(self):
    # Dạng 3: Phân tích cấu tạo thập phân và giải thích ảnh hưởng của chữ số 0 trong phần thập phân
    digs = random.sample([1, 2, 3, 4, 5, 6, 7, 8, 9], 5)
    a, b, c, d, e = digs
    # Compare A = -ab,cde and B = -ab,c0e vs C = -ab,ce
    sA = '-%s%s,%s%s%s' % (a, b, c, d, e)
    sB = '-%s%s,%s0%s' % (a, b, c, e)
    sB_pad = '-%s%s,%s%s0' % (a, b, c, e)
    sC = '-%s%s,%s%s' % (a, b, c, e)

    noidungcauhoi = ('''Cho ba số thập phân âm $A = %s$; $B = %s$ và $C = %s$.
\\begin{enumEX}[a)]{1}
\\item Hãy chỉ rõ phần số nguyên và các chữ số ở hàng phần mười, phần trăm, phần nghìn của số $A$.
\\item Giải thích vì sao hai số $B$ và $C$ không bằng nhau, rồi so sánh hai số $B$ và $C$.
\\end{enumEX}''' % (sA, sB, sC))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Trong số $A = %s$:\\\\
Phần số nguyên là $-%s%s$ (gồm chữ số $%s$ hàng chục và $%s$ hàng đơn vị).\\\\
Phần thập phân gồm: chữ số $%s$ ở hàng phần mười, chữ số $%s$ ở hàng phần trăm, chữ số $%s$ ở hàng phần nghìn.
\\item Số $B = %s$ có chữ số $0$ ở hàng phần trăm và chữ số $%s$ ở hàng phần nghìn; còn số $C = %s = %s$ có chữ số $%s$ ở hàng phần trăm và chữ số $0$ ở hàng phần nghìn. Vì chữ số $0$ nằm giữa dấu phẩy và chữ số $%s$ ở $B$ nên không thể bỏ đi được, do đó $B \\ne C$.\\\\
Xét hai số đối dương: vì $%s%s,%s0%s < %s%s,%s%s0$ nên $%s > %s$, tức là $B > C$.
\\end{enumEX}''' % (
        sA, a, b, a, b, c, d, e,
        sB, e, sC, sB_pad, e, e,
        a, b, c, e, a, b, c, e, sB, sC
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
