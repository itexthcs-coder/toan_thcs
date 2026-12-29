# -*- coding: utf-8 -*-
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


def _fmt_int_sep(n):
    s = str(abs(int(n)))
    if len(s) >= 4:
        parts = []
        while s:
            parts.append(s[-3:])
            s = s[:-3]
        out = '\\,'.join(reversed(parts))
    else:
        out = s
    if n < 0:
        return '-' + out
    return out


def _fmt_dec(val):
    if isinstance(val, Fraction):
        d = Decimal(val.numerator) / Decimal(val.denominator)
    elif isinstance(val, Decimal):
        d = val
    else:
        d = Decimal(str(val))
    s = format(d, 'f')
    if '.' in s:
        ip, fp = s.split('.')
        fp = fp.rstrip('0')
        s = ip + '.' + fp if fp else ip
    if s == '-0':
        s = '0'
    neg = s.startswith('-')
    body = s[1:] if neg else s
    if '.' in body:
        ip, fp = body.split('.')
        return ('-' if neg else '') + _fmt_int_sep(int(ip)) + ',' + fp
    return ('-' if neg else '') + _fmt_int_sep(int(body))


def _fmt_dec_fixed(val, places):
    d = val if isinstance(val, Decimal) else Decimal(str(val))
    if places <= 0:
        return _fmt_int_sep(int(d))
    s = format(d, '.%df' % places)
    ip, fp = s.split('.')
    if ip == '-0' and Decimal(s) == 0:
        ip = '0'
    if ip.startswith('-'):
        return '-' + _fmt_int_sep(abs(int(ip))) + ',' + fp
    return _fmt_int_sep(int(ip)) + ',' + fp


def _round_dec(d, q_str):
    q = Decimal(q_str)
    neg = d < 0
    r = abs(d).quantize(q, rounding=ROUND_HALF_UP)
    if r == 0:
        return Decimal('0')
    return -r if neg else r


def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return _fmt_dec(Decimal(f.numerator))
    if f.numerator < 0:
        return '-\\dfrac{%d}{%d}' % (-f.numerator, f.denominator)
    return '\\dfrac{%d}{%d}' % (f.numerator, f.denominator)


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang11_p4_b4_c7_ds6(self):
    # Dạng 11: Tìm các số tự nhiên n chia hết cho k thỏa mãn bất đẳng thức kép tỉ số phần trăm
    m = random.choice([20, 25, 40, 50])
    k = random.choice([3, 4, 5])
    while True:
        nmin = randint(14, 30)
        nmax = nmin + randint(12, 22)
        A = Decimal(nmin * m) / Decimal(100) - Decimal('0.1')
        B = Decimal(nmax * m) / Decimal(100) + Decimal('0.1')
        in_range = [v for v in range(nmin - 2, nmax + 3) if A < Decimal(v * m) / Decimal(100) < B]
        div_k = [v for v in in_range if v % k == 0]
        if len(div_k) >= 3:
            break

    s_div = ', '.join(str(v) for v in div_k)
    tot = sum(div_k)
    noidungcauhoi = (
        'Tìm các số tự nhiên $n$ thỏa mãn điều kiện $%s < %d\\%% \\cdot n < %s$ và $n$ chia hết cho $%d$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xác định khoảng giá trị của số tự nhiên $n$.\n'
        '\\item Liệt kê tất cả các số tự nhiên $n$ thỏa mãn cả hai điều kiện trên và tính tổng của chúng.\n'
        '\\end{enumEX}'
    ) % (_fmt_dec(A), m, _fmt_dec(B), k)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chia cả ba vế của $%s < %d\\%% \\cdot n < %s$ cho $\\dfrac{%d}{100}$ ta được:\\\\\n'
        '$%s < n < %s$. Vì $n$ là số tự nhiên nên $%d \\le n \\le %d$.\n'
        '\\item Trong các số tự nhiên từ $%d$ đến $%d$, các số chia hết cho $%d$ là: $%s$.\\\\\n'
        'Tổng các số thỏa mãn là: $%s = %d$.\n'
        '\\end{enumEX}'
    ) % (
        _fmt_dec(A), m, _fmt_dec(B), m,
        _fmt_dec(A * 100 / m), _fmt_dec(B * 100 / m), in_range[0], in_range[-1],
        in_range[0], in_range[-1], k, s_div,
        ' + '.join(str(v) for v in div_k), tot
    )
    return _p4_wrap(noidungcauhoi, loigiai)
