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

def bt_dang18_p4_b2_c7_ds6(self):
    # Dạng 18 (Thực tế): Tiêu thụ nhiên liệu và chi phí hai chặng hành trình (mở rộng Vận dụng 2 B29)
    rate = Fraction(random.choice([16, 18, 22]), 10) # lít / 100 km
    price = random.choice([18500, 21200, 22400])
    d1 = random.choice([120, 150])
    d2 = random.choice([80, 100])
    tot_d = d1 + d2
    lit_tot = rate * Fraction(tot_d, 100)
    cost_tot = int(lit_tot * price)
    budget = ((cost_tot // 50000) + 2) * 50000
    rem = budget - cost_tot

    noidungcauhoi = ('''Một chiếc xe máy có mức tiêu thụ nhiên liệu là $%s$ lít xăng trên mỗi $100\\text{ km}$. Biết giá một lít xăng là $%s$ đồng. Người lái xe đi hai chặng liên tiếp dài $%s\\text{ km}$ và $%s\\text{ km}$.
\\begin{enumEX}[a)]{1}
\\item Tính tổng lượng xăng xe đã tiêu thụ và tổng số tiền xăng phải trả cho cả hành trình.
\\item Nếu người đó mang theo $%s$ đồng để trả tiền xăng thì sau khi đổ xăng xong còn thừa bao nhiêu tiền?
\\end{enumEX}''' % (
        _fmt_dec(rate), '{:,}'.format(price).replace(',', '\\,'), d1, d2,
        '{:,}'.format(budget).replace(',', '\\,')
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Tổng quãng đường đã đi là: $%s + %s = %s\\text{ (km)}$.\\\\
Tổng lượng xăng tiêu thụ là: $%s \\cdot (%s : 100) = %s$ (lít).\\\\
Tổng số tiền xăng phải trả là: $%s \\cdot %s = %s$ (đồng).
\\item Số tiền còn thừa sau khi trả tiền xăng là: $%s - %s = %s$ (đồng).
\\end{enumEX}''' % (
        d1, d2, tot_d,
        _fmt_dec(rate), tot_d, _fmt_dec(lit_tot),
        _fmt_dec(lit_tot), '{:,}'.format(price).replace(',', '\\,'), '{:,}'.format(cost_tot).replace(',', '\\,'),
        '{:,}'.format(budget).replace(',', '\\,'), '{:,}'.format(cost_tot).replace(',', '\\,'), '{:,}'.format(rem).replace(',', '\\,')
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
