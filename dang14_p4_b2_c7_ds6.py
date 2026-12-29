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

def bt_dang14_p4_b2_c7_ds6(self):
    # Dạng 14: Tính nhanh hai dãy số thập phân quy luật (ghép cặp đan dấu và đối xứng bù tròn)
    d = Fraction(random.choice([2, 3, 5]), 10)
    n_pairs = random.choice([5, 6, 8])
    ans1 = -n_pairs * d

    # Sequence 2: (-2,5) + (-1,5) + (-0,5) + 0,5 + 1,5 + 2,5 + 3,5 = 3,5!
    step2 = Fraction(1, 1)
    start2 = -Fraction(random.choice([25, 35]), 10)
    # 7 or 9 terms ending one step past -start2 -> sum = -start2 + 1!
    terms2 = [start2 + i * step2 for i in range(int((-start2) * 2) + 2)]
    ans2 = terms2[-1]

    noidungcauhoi = ('''Tính hợp lý giá trị của hai tổng sau:
\\begin{enumEX}[a)]{1}
\\item $S_1 = %s - %s + %s - %s + \\cdots + %s - %s$.
\\item $S_2 = (%s) + (%s) + \\cdots + %s + %s$.
\\end{enumEX}''' % (
        _fmt_dec(d), _fmt_dec(2 * d), _fmt_dec(3 * d), _fmt_dec(4 * d),
        _fmt_dec((2 * n_pairs - 1) * d), _fmt_dec(2 * n_pairs * d),
        _fmt_dec(terms2[0]), _fmt_dec(terms2[1]), _fmt_dec(terms2[-2]), _fmt_dec(terms2[-1])
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Dãy có $%s$ cặp số hạng, mỗi cặp có giá trị bằng $-%s$:\\\\
$S_1 = (%s - %s) + (%s - %s) + \\cdots + (%s - %s) = %s \\cdot (-%s) = %s$.
\\item Ghép từng cặp số đối nhau cộng lại bằng $0$:\\\\
$S_2 = [(%s) + %s] + [(%s) + %s] + \\cdots + %s = %s$.
\\end{enumEX}''' % (
        n_pairs, _fmt_dec(d),
        _fmt_dec(d), _fmt_dec(2 * d), _fmt_dec(3 * d), _fmt_dec(4 * d),
        _fmt_dec((2 * n_pairs - 1) * d), _fmt_dec(2 * n_pairs * d),
        n_pairs, _fmt_dec(d), _fmt_dec(ans1),
        _fmt_dec(terms2[0]), _fmt_dec(-terms2[0]), _fmt_dec(terms2[1]), _fmt_dec(-terms2[1]), _fmt_dec(ans2), _fmt_dec(ans2)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
