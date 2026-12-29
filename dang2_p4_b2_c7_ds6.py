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

def _fmt_dec(val):
    if isinstance(val, Fraction):
        d = Decimal(val.numerator) / Decimal(val.denominator)
    elif isinstance(val, Decimal):
        d = val
    else:
        d = Decimal(str(val))
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    return s.replace('.', ',')

def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang2_p4_b2_c7_ds6(self):
    # Dạng 2: Thực hiện phép nhân và phép chia hai số thập phân âm và khác dấu
    x1 = -Fraction(random.choice([3125, 4125, 5125]), 1000)
    y1 = -Fraction(random.choice([16, 24, 32]), 10)
    p1 = x1 * y1

    q2 = -Fraction(random.choice([245, 365, 388]), 10)
    d2 = Fraction(random.choice([625, 125]), 1000) if random.choice([True, False]) else Fraction(25, 100)
    if d2 == Fraction(25, 100):
        q2 = -Fraction(random.choice([244, 368, 428]), 10)
    num2 = -q2 * d2 # positive, divide by -d2!
    y2 = -d2

    noidungcauhoi = ('''Thực hiện các phép nhân, chia số thập phân sau:
\\begin{enumEX}[a)]{1}
\\item $(%s) \\cdot (%s)$.
\\item $%s : (%s)$ và $(%s) : (%s)$.
\\end{enumEX}''' % (_fmt_dec(x1), _fmt_dec(y1), _fmt_dec(num2), _fmt_dec(y2), _fmt_dec(-num2), _fmt_dec(y2)))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Nhân hai số thập phân cùng dấu âm:\\\\
$(%s) \\cdot (%s) = %s \\cdot %s = %s$.
\\item Thực hiện phép chia số thập phân:\\\\
$%s : (%s) = -(%s : %s) = %s$;\\\\
$(%s) : (%s) = %s : %s = %s$.
\\end{enumEX}''' % (
        _fmt_dec(x1), _fmt_dec(y1), _fmt_dec(-x1), _fmt_dec(-y1), _fmt_dec(p1),
        _fmt_dec(num2), _fmt_dec(y2), _fmt_dec(num2), _fmt_dec(d2), _fmt_dec(q2),
        _fmt_dec(-num2), _fmt_dec(y2), _fmt_dec(num2), _fmt_dec(d2), _fmt_dec(-q2)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
