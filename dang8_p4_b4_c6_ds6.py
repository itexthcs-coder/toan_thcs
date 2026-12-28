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

def bt_dang8_p4_b4_c6_ds6(self):
    # Dạng 8: Tìm x dạng đặt x làm thừa số chung và dạng tích hai thừa số bằng 0
    while True:
        fa = Fraction(random.choice([2, 3, 5]), random.choice([3, 4, 7]))
        fb = Fraction(random.choice([1, 2, 3]), random.choice([2, 5, 6]))
        fc = Fraction(random.choice([-5, -3, 3, 5]), random.choice([4, 6, 8]))
        coef = fa + fb
        if fa.denominator > 1 and fb.denominator > 1 and fc.denominator > 1 and coef != 0 and coef != 1:
            xA = fc / coef
            if xA.denominator > 1:
                break

    while True:
        p = Fraction(random.choice([2, 3, 5]), random.choice([3, 4, 5]))
        r = Fraction(random.choice([2, 3, 4]), random.choice([3, 5, 7]))
        u = Fraction(random.choice([1, 2, 3]), random.choice([2, 4, 5]))
        xB1 = p
        xB2 = -u / r
        if p.denominator > 1 and r.denominator > 1 and u.denominator > 1 and xB2.denominator > 1 and xB1 != xB2:
            break

    noidungcauhoi = ('''Tìm phân số $x$, biết:
\\begin{enumEX}[a)]{1}
\\item $%s x + %s x = %s$.
\\item $\\left(x - %s\\right) \\cdot \\left(%s x + %s\\right) = 0$.
\\end{enumEX}''' % (
        fmt_num(fa), fmt_num(fb), fmt_num(fc),
        fmt_num(p), fmt_num(r), fmt_num(u)
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đặt $x$ làm thừa số chung (tính chất phân phối):\\\\
$\\left(%s + %s\\right) \\cdot x = %s \\Rightarrow %s \\cdot x = %s$.\\\\
Suy ra $x = %s : %s = %s \\cdot %s = %s$.
\\item Một tích bằng $0$ khi và chỉ khi có ít nhất một thừa số bằng $0$:\\\\
\\textit{Trường hợp 1:} $x - %s = 0 \\Rightarrow x = %s$.\\\\
\\textit{Trường hợp 2:} $%s x + %s = 0 \\Rightarrow %s x = %s \\Rightarrow x = %s : %s = %s$.\\\\
Vậy $x \\in \\left\\{%s;\\;%s\\right\\}$.
\\end{enumEX}''' % (
        fmt_num(fa), fmt_num(fb), fmt_num(fc), fmt_num(coef), fmt_num(fc),
        fmt_num(fc), fmt_num(coef), fmt_num(fc), fmt_num(Fraction(1) / coef), fmt_num(xA),
        fmt_num(p), fmt_num(xB1),
        fmt_num(r), fmt_num(u), fmt_num(r), fmt_num(-u), fmt_num(-u), fmt_num(r), fmt_num(xB2),
        fmt_num(xB1), fmt_num(xB2)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
