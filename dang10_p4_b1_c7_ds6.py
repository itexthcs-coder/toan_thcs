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

def bt_dang10_p4_b1_c7_ds6(self):
    # Dạng 10: Lập tất cả 6 số thập phân âm dạng -a,bc từ 3 chữ số khác 0 và sắp xếp
    digs = sorted(random.sample([1, 2, 3, 4, 5, 6, 7, 8, 9], 3))
    d1, d2, d3 = digs
    # 6 negative decimals in descending order (smallest abs first):
    perms_asc_abs = [
        (d1, d2, d3), (d1, d3, d2),
        (d2, d1, d3), (d2, d3, d1),
        (d3, d1, d2), (d3, d2, d1)
    ]
    neg_desc = ['-%s,%s%s' % p for p in perms_asc_abs]
    neg_asc = list(reversed(neg_desc))

    noidungcauhoi = ('''Cho ba thẻ chữ số $%s$, $%s$, $%s$.
\\begin{enumEX}[a)]{1}
\\item Hãy viết tất cả các số thập phân âm có dạng $-\\overline{a,bc}$ sử dụng cả ba chữ số đã cho (mỗi chữ số dùng đúng một lần).
\\item Sắp xếp các số vừa lập được theo thứ tự từ bé đến lớn và chỉ ra cặp hai số gần $0$ nhất và xa $0$ nhất.
\\end{enumEX}''' % (d1, d2, d3))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Từ ba chữ số $%s$, $%s$, $%s$, có tất cả $6$ số thập phân âm dạng $-\\overline{a,bc}$ là:\\\\
$%s$.
\\item Xét các số đối dương theo thứ tự tăng dần: $%s$.\\\\
Đổi dấu và đảo chiều bất đẳng thức, thứ tự từ bé đến lớn của sáu số là:\\\\
$%s$.\\\\
Số gần $0$ nhất (lớn nhất) là $%s$; số xa $0$ nhất (nhỏ nhất) là $%s$.
\\end{enumEX}''' % (
        d1, d2, d3,
        ';\\;'.join(neg_desc),
        ' < '.join(s[1:] for s in neg_desc),
        ' < '.join(neg_asc),
        neg_desc[0], neg_asc[0]
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
