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

def bt_dang19_p4_b2_c7_ds6(self):
    # Dạng 19 (Thực tế): Quản lý tài khoản vay ngân hàng có số dư âm qua ba giao dịch (mở rộng Vận dụng 3)
    bal0 = -Fraction(random.choice([1252, 1484, 1628]), 1000) # tỉ đồng
    bal1 = bal0 / 2
    pay2 = Fraction(random.choice([25, 32]), 100)
    bal2 = bal1 + pay2
    borrow3 = Fraction(random.choice([12, 15]), 100)
    bal3 = bal2 - borrow3

    noidungcauhoi = ('''Tài khoản vay ngân hàng của một chủ xưởng gỗ hiện có số dư là $%s$ tỉ đồng. Trong tháng, chủ xưởng thực hiện ba giao dịch: (1) Trả được một nửa khoản vay ban đầu; (2) Nộp thêm $%s$ tỉ đồng vào tài khoản; (3) Rút vay thêm $%s$ tỉ đồng để mua nguyên liệu.
\\begin{enumEX}[a)]{1}
\\item Tính số dư trong tài khoản sau mỗi giao dịch (1), (2), (3).
\\item Cuối tháng chủ xưởng còn nợ ngân hàng bao nhiêu tỉ đồng và cần nộp thêm ít nhất bao nhiêu tỉ đồng để đưa số dư về mức $0$?
\\end{enumEX}''' % (_fmt_dec(bal0), _fmt_dec(pay2), _fmt_dec(borrow3)))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Số dư tài khoản sau từng giao dịch:\\\\
Sau giao dịch (1): $%s : 2 = %s$ (tỉ đồng).\\\\
Sau giao dịch (2): $%s + %s = %s$ (tỉ đồng).\\\\
Sau giao dịch (3): $%s - %s = %s$ (tỉ đồng).
\\item Cuối tháng tài khoản có số dư âm $%s$ tỉ đồng, nghĩa là chủ xưởng còn nợ ngân hàng $%s$ tỉ đồng và cần nộp thêm đúng $%s$ tỉ đồng để số dư bằng $0$.
\\end{enumEX}''' % (
        _fmt_dec(bal0), _fmt_dec(bal1),
        _fmt_dec(bal1), _fmt_dec(pay2), _fmt_dec(bal2),
        _fmt_dec(bal2), _fmt_dec(borrow3), _fmt_dec(bal3),
        _fmt_dec(bal3), _fmt_dec(-bal3), _fmt_dec(-bal3)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
