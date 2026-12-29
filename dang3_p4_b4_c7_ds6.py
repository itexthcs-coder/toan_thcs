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

def bt_dang3_p4_b4_c7_ds6(self):
    # Dạng 3: Tính và so sánh hai giá trị phần trăm thập phân của hai số khác nhau
    p1 = Decimal(random.choice(['7.5', '12.5', '17.5']))
    a = Decimal(random.choice([120, 160, 200, 240, 320]))
    p2 = Decimal(random.choice(['6.5', '8.5', '14.5', '22.5']))
    b = Decimal(random.choice([100, 160, 200, 240]))
    A = (a * p1) / Decimal(100)
    B = (b * p2) / Decimal(100)
    while A == B:
        b += Decimal(40)
        B = (b * p2) / Decimal(100)
    pct_AB = _round_dec((A * Decimal(100)) / B, '0.1')
    diff = abs(A - B)

    noidungcauhoi = (
        'Cho $A$ bằng $%s\\%%$ của $%s$ và $B$ bằng $%s\\%%$ của $%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính giá trị của $A$ và $B$.\n'
        '\\item Tính hiệu $|A - B|$ và tỉ số phần trăm của $A$ so với $B$ (làm tròn kết quả tỉ số phần trăm đến hàng phần mười).\n'
        '\\end{enumEX}'
    ) % (_fmt_dec(p1), _fmt_dec(a), _fmt_dec(p2), _fmt_dec(b))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Ta có:\\\\\n'
        '$A = %s \\cdot \\dfrac{%s}{100} = %s$;\\\\\n'
        '$B = %s \\cdot \\dfrac{%s}{100} = %s$.\n'
        '\\item Hiệu $|A - B| = |%s - %s| = %s$.\\\\\n'
        'Tỉ số phần trăm của $A$ so với $B$ là $\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (
        _fmt_dec(a), _fmt_dec(p1), _fmt_dec(A),
        _fmt_dec(b), _fmt_dec(p2), _fmt_dec(B),
        _fmt_dec(A), _fmt_dec(B), _fmt_dec(diff),
        _fmt_dec(A), _fmt_dec(B), _fmt_dec(pct_AB)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
