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

def bt_dang5_p4_b4_c6_ds6(self):
    # Dạng 5: Tính hợp lý bằng tính chất phân phối (gồm ba tích và đổi phép chia trước khi đặt thừa số chung)
    while True:
        fa = Fraction(random.choice([-7, -5, 5, 7]), random.choice([11, 13, 17, 19]))
        p = random.choice([7, 9, 11, 13])
        m = random.choice([i for i in range(4, 15) if math.gcd(i, p) == 1])
        n = random.choice([i for i in range(2, 12) if math.gcd(i, p) == 1 and i != m])
        s = random.choice([1, 2])
        k = s * p - (m - n)
        if k > 0 and k != m and k != n and math.gcd(k, p) == 1:
            break

    fm, fn, fk = Fraction(m, p), Fraction(n, p), Fraction(k, p)
    ansA = fa * (fm - fn + fk)

    while True:
        fb = Fraction(random.choice([3, 5, 7, 9]), random.choice([11, 13, 17]))
        d_inv = Fraction(random.choice([3, 4, 5]), random.choice([7, 8, 9]))
        d_orig = Fraction(1) / d_inv
        u = Fraction(random.choice([5, 7, 9]), random.choice([4, 5, 6]))
        v = random.choice([1, 2])
        w = Fraction(v, 1) - (u + d_inv)
        # Ensure clean subtraction or addition: fb : d_orig + fb * u - fb * w -> wait make fb*d_inv + fb*u + fb*w
        if d_orig.denominator > 1 and u.denominator > 1:
            w = Fraction(3, 1) - d_inv - u
            if w > 0 and w.denominator > 1 and w != d_inv and w != u:
                break

    ansB = fb * (d_inv + u + w)

    noidungcauhoi = ('''Tính hợp lý giá trị của các biểu thức sau:
\\begin{enumEX}[a)]{1}
\\item $A = %s \\cdot %s - %s \\cdot %s + %s \\cdot %s$.
\\item $B = %s : %s + %s \\cdot %s + %s \\cdot %s$.
\\end{enumEX}''' % (
        fmt_num(fa), fmt_num(fm), fmt_num(fa), fmt_num(fn), fmt_num(fa), fmt_num(fk),
        fmt_num(fb), fmt_num(d_orig), fmt_num(fb), fmt_num(u), fmt_num(fb), fmt_num(w)
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đặt thừa số chung $%s$ ra ngoài ngoặc theo tính chất phân phối:\\\\
$A = %s \\cdot \\left(%s - %s + %s\\right) = %s \\cdot %s = %s$.
\\item Đổi phép chia cho $%s$ thành phép nhân với $%s$, rồi đặt thừa số chung $%s$:\\\\
$B = %s \\cdot %s + %s \\cdot %s + %s \\cdot %s = %s \\cdot \\left(%s + %s + %s\\right) = %s \\cdot 3 = %s$.
\\end{enumEX}''' % (
        fmt_num(fa), fmt_num(fa), fmt_num(fm), fmt_num(fn), fmt_num(fk), fmt_num(fa), fmt_num(fm - fn + fk), fmt_num(ansA),
        fmt_num(d_orig), fmt_num(d_inv), fmt_num(fb),
        fmt_num(fb), fmt_num(d_inv), fmt_num(fb), fmt_num(u), fmt_num(fb), fmt_num(w),
        fmt_num(fb), fmt_num(d_inv), fmt_num(u), fmt_num(w), fmt_num(fb), fmt_num(ansB)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
