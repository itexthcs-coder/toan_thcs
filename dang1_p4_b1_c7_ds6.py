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

def bt_dang1_p4_b1_c7_ds6(self):
    # Dạng 1: Phân loại dãy số gồm phân số thập phân, số thập phân âm, số nguyên âm, phân số rút gọn được và không rút gọn được
    n_pos10 = random.choice([17, 29, 43, 61])
    n_neg1000 = -random.choice([13, 37, 89, 107])
    k_red = random.choice([3, 7, 9])
    m_red = random.choice([1, 2, 3, 4])
    num_red, den_red = -m_red * k_red, 5 * k_red
    dec_red = _fmt_dec_int_p10(-2 * m_red, 1)

    n_bad = random.choice([5, 7, 11, 13])
    d_bad = random.choice([3, 7, 9, 11])
    while math.gcd(n_bad, d_bad) != 1:
        n_bad += 1

    dec_neg = _fmt_dec_int_p10(-random.choice([125, 245, 315, 425]), 2)
    int_neg = -random.choice([9, 14, 18, 25])

    noidungcauhoi = ('''Cho tập hợp các số: $\\dfrac{%s}{10}$; $\\dfrac{%s}{1\\,000}$; $\\dfrac{%s}{%s}$; $\\dfrac{-%s}{%s}$; $%s$; $%s$.
\\begin{enumEX}[a)]{1}
\\item Hãy chỉ ra các phân số thập phân và các số thập phân âm có trong tập hợp trên.
\\item Trong hai phân số chưa phải phân số thập phân là $\\dfrac{%s}{%s}$ và $\\dfrac{-%s}{%s}$, phân số nào có thể viết dưới dạng số thập phân? Hãy thực hiện phép đổi và giải thích cho phân số còn lại.
\\end{enumEX}''' % (
        n_pos10, n_neg1000, num_red, den_red, n_bad, d_bad, dec_neg, int_neg,
        num_red, den_red, n_bad, d_bad
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Các phân số thập phân (có mẫu là lũy thừa của $10$) là: $\\dfrac{%s}{10}$ và $\\dfrac{%s}{1\\,000}$.\\\\
Số thập phân âm duy nhất cho sẵn là $%s$ (lưu ý $%s$ là số nguyên âm, không phải số thập phân âm).
\\item Phân số $\\dfrac{%s}{%s}$ có thể rút gọn và viết dưới dạng phân số thập phân:\\\\
$\\dfrac{%s}{%s} = \\dfrac{-%s}{5} = \\dfrac{-%s}{10} = %s$.\\\\
Phân số $\\dfrac{-%s}{%s}$ đã tối giản và mẫu số $%s$ có ước nguyên tố là $%s$ khác $2$ và $5$, nên không thể viết thành phân số thập phân (do đó không viết được thành số thập phân hữu hạn).
\\end{enumEX}''' % (
        n_pos10, n_neg1000, dec_neg, int_neg,
        num_red, den_red, num_red, den_red, m_red, 2 * m_red, dec_red,
        n_bad, d_bad, d_bad, d_bad
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
