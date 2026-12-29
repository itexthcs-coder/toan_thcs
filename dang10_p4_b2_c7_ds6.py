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

def bt_dang10_p4_b2_c7_ds6(self):
    # Dạng 10: Chọn cặp số từ tập bốn số cho trước tạo hiệu, thương và cực trị (mở rộng Thử thách nhỏ)
    a = -Fraction(random.choice([24, 32, 48]), 10)
    b = -Fraction(random.choice([25, 45, 75]), 100)
    c = Fraction(random.choice([80, 120, 150]), 1)
    d = -Fraction(1, 10)
    diff_cb = c - b
    quot_ad = a / d
    max_diff = c - a
    min_prod = c * a

    noidungcauhoi = ('''Trên bảng viết bốn số: $%s$; $%s$; $%s$; $%s$.
\\begin{enumEX}[a)]{1}
\\item Để thực hiện phép trừ được kết quả $%s$ và phép chia được kết quả $%s$, mỗi phép tính cần chọn hai số nào theo đúng thứ tự?
\\item Chọn hai trong bốn số đã cho để lập được hiệu lớn nhất và tích nhỏ nhất. Tính các giá trị đó.
\\end{enumEX}''' % (
        _fmt_dec(a), _fmt_dec(b), _fmt_dec(c), _fmt_dec(d),
        _fmt_dec(diff_cb), _fmt_dec(quot_ad)
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Ta có $%s - (%s) = %s + %s = %s$ nên phép trừ cần chọn $%s$ và $%s$.\\\\
Ta có $(%s) : (%s) = %s$ nên phép chia cần chọn $%s$ và $%s$.
\\item Trong bốn số trên, số lớn nhất là $%s$ và số nhỏ nhất là $%s$.\\\\
• Hiệu lớn nhất lập được là: $%s - (%s) = %s$.\\\\
• Tích âm có phần dương đối lớn nhất (tức tích nhỏ nhất) là: $%s \\cdot (%s) = %s$.
\\end{enumEX}''' % (
        _fmt_dec(c), _fmt_dec(b), _fmt_dec(c), _fmt_dec(-b), _fmt_dec(diff_cb), _fmt_dec(c), _fmt_dec(b),
        _fmt_dec(a), _fmt_dec(d), _fmt_dec(quot_ad), _fmt_dec(a), _fmt_dec(d),
        _fmt_dec(c), _fmt_dec(a),
        _fmt_dec(c), _fmt_dec(a), _fmt_dec(max_diff),
        _fmt_dec(c), _fmt_dec(a), _fmt_dec(min_prod)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
