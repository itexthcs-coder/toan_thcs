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

def _fmt_raw_frac(p, q):
    return '\\dfrac{%s}{%s}' % (p, q)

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

def bt_dang2_p4_b4_c6_ds6(self):
    # Dạng 2: Thực hiện phép chia phân số, kiểm chứng bằng phép nhân và tìm phân số nghịch đảo
    while True:
        a = random.choice([-12, -10, -9, -8, 8, 9, 10, 12])
        b = random.choice([5, 7, 11, 14, 15])
        c = random.choice([-6, -4, 4, 6])
        d = random.choice([-5, -3, 3, 5])
        if math.gcd(abs(a), b) == 1 and math.gcd(abs(c), abs(d)) == 1 and (c < 0 or d < 0):
            f1 = Fraction(a, b)
            f2 = Fraction(c, d)
            qA = f1 / f2
            if qA.denominator > 1 and math.gcd(abs(a * d), abs(b * c)) > 1:
                break

    while True:
        m = random.choice([-9, -6, -4, 6, 8, 9])
        p = random.choice([-5, -3, 3, 4, 5])
        q = random.choice([4, 5, 7, 8, 10])
        if math.gcd(abs(p), q) == 1:
            f3 = Fraction(p, q)
            qB = Fraction(m) / f3
            if qB.denominator > 1:
                break

    noidungcauhoi = ('''Thực hiện các phép chia sau và kiểm chứng lại kết quả:
\\begin{enumEX}[a)]{1}
\\item Tính $A = %s : %s$, sau đó lấy thương nhân với số chia để kiểm chứng lại số bị chia.
\\item Tính $B = %s : %s$ rồi tìm phân số nghịch đảo của $B$.
\\end{enumEX}''' % (
        _fmt_raw_frac(a, b), _fmt_raw_frac(c, d),
        _fmt_int_op(m), fmt_num(f3)
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đổi phép chia thành phép nhân với phân số nghịch đảo của số chia:\\\\
$A = %s : %s = %s \\cdot %s = \\dfrac{%s \\cdot %s}{%s \\cdot %s} = %s$.\\\\
Kiểm chứng: $A \\cdot %s = %s \\cdot %s = %s$ (đúng bằng số bị chia).
\\item Thực hiện phép chia số nguyên cho phân số:\\\\
$B = %s : %s = %s \\cdot %s = %s$.\\\\
Phân số nghịch đảo của $B = %s$ là $%s$ (vì $%s \\cdot %s = 1$).
\\end{enumEX}''' % (
        _fmt_raw_frac(a, b), _fmt_raw_frac(c, d), _fmt_raw_frac(a, b), _fmt_raw_frac(d, c),
        _fmt_int_op(a), _fmt_int_op(d), b, _fmt_int_op(c), fmt_num(qA),
        _fmt_raw_frac(c, d), fmt_num(qA), _fmt_raw_frac(c, d), fmt_num(f1),
        _fmt_int_op(m), fmt_num(f3), _fmt_int_op(m), fmt_num(Fraction(1) / f3), fmt_num(qB),
        fmt_num(qB), fmt_num(Fraction(1) / qB), fmt_num(qB), fmt_num(Fraction(1) / qB)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
