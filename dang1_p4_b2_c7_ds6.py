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

def bt_dang1_p4_b2_c7_ds6(self):
    # Dạng 1: Thực hiện đầy đủ các phép cộng, trừ số thập phân âm và khác dấu
    a1 = -Fraction(random.choice([1245, 2365, 3415]), 1000)
    b1 = -Fraction(random.choice([845, 1275, 1535]), 100)
    s1 = a1 + b1

    a2 = Fraction(random.choice([1472, 2138, 2471]), 100)
    b2 = Fraction(random.choice([3275, 4185, 5264]), 100)
    s2 = a2 - b2

    a3 = -Fraction(random.choice([11254, 14326]), 1000)
    b3 = -Fraction(random.choice([735, 845]), 100)
    s3 = a3 - b3

    noidungcauhoi = ('''Thực hiện các phép tính cộng, trừ số thập phân sau (trình bày rõ các bước theo quy tắc):
\\begin{enumEX}[a)]{1}
\\item $(%s) + (%s)$.
\\item $%s - %s$ và $(%s) - (%s)$.
\\end{enumEX}''' % (_fmt_dec(a1), _fmt_dec(b1), _fmt_dec(a2), _fmt_dec(b2), _fmt_dec(a3), _fmt_dec(b3)))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Cộng hai số thập phân âm:\\\\
$(%s) + (%s) = -(%s + %s) = %s$.
\\item Đưa phép trừ về phép cộng với số đối:\\\\
$%s - %s = %s + (-%s) = -(%s - %s) = %s$;\\\\
$(%s) - (%s) = (%s) + %s = -(%s - %s) = %s$.
\\end{enumEX}''' % (
        _fmt_dec(a1), _fmt_dec(b1), _fmt_dec(-a1), _fmt_dec(-b1), _fmt_dec(s1),
        _fmt_dec(a2), _fmt_dec(b2), _fmt_dec(a2), _fmt_dec(b2), _fmt_dec(b2), _fmt_dec(a2), _fmt_dec(s2),
        _fmt_dec(a3), _fmt_dec(b3), _fmt_dec(a3), _fmt_dec(-b3), _fmt_dec(-a3), _fmt_dec(-b3), _fmt_dec(s3)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
