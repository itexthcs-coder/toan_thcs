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

def bt_dang7_p4_b4_c6_ds6(self):
    # Dạng 7: Giải phương trình tìm x có chứa phép nhân, chia và dấu ngoặc
    while True:
        fa = Fraction(random.choice([2, 3, 4]), random.choice([3, 5, 7]))
        fb = Fraction(random.choice([1, 2, 3]), random.choice([2, 4, 5]))
        fc = Fraction(random.choice([2, 3, 5]), random.choice([3, 4, 6]))
        fd = Fraction(random.choice([-3, -2, 2, 3]), random.choice([4, 5]))
        if fa.denominator > 1 and fb.denominator > 1 and fc.denominator > 1 and fd.denominator > 1:
            bracket = fd * fc
            ax = bracket + fb
            x1 = ax / fa
            if x1 != 0 and x1.denominator > 1:
                break

    while True:
        ga = Fraction(random.choice([3, 4, 5]), random.choice([2, 4, 6]))
        gb = Fraction(random.choice([2, 3, 5]), random.choice([3, 4, 7]))
        gc = Fraction(random.choice([-2, -1, 1, 2]), random.choice([3, 4, 5]))
        if ga.denominator > 1 and gb.denominator > 1 and gc.denominator > 1 and ga != gc:
            rhs2 = ga - gc
            x2 = gb / rhs2
            if x2 != 0 and x2.denominator > 1:
                break

    noidungcauhoi = ('''Tìm $x$, biết:
\\begin{enumEX}[a)]{1}
\\item $\\left(%s x - %s\\right) : %s = %s$.
\\item $%s - %s : x = %s$.
\\end{enumEX}''' % (
        fmt_num(fa), fmt_num(fb), fmt_num(fc), fmt_num(fd),
        fmt_num(ga), fmt_num(gb), fmt_num(gc)
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Ta có:\\\\
$%s x - %s = %s \\cdot %s = %s$.\\\\
$%s x = %s + %s = %s$.\\\\
$x = %s : %s = %s \\cdot %s = %s$.
\\item Ta có:\\\\
$%s : x = %s - %s = %s$.\\\\
$x = %s : %s = %s \\cdot %s = %s$.
\\end{enumEX}''' % (
        fmt_num(fa), fmt_num(fb), fmt_num(fd), fmt_num(fc), fmt_num(bracket),
        fmt_num(fa), fmt_num(bracket), fmt_num(fb), fmt_num(ax),
        fmt_num(ax), fmt_num(fa), fmt_num(ax), fmt_num(Fraction(1) / fa), fmt_num(x1),
        fmt_num(gb), fmt_num(ga), fmt_num(gc), fmt_num(rhs2),
        fmt_num(gb), fmt_num(rhs2), fmt_num(gb), fmt_num(Fraction(1) / rhs2), fmt_num(x2)
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
