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

def bt_dang4_p4_b4_c7_ds6(self):
    # Dạng 4: Giải hai phương trình tìm x chứa tỉ số phần trăm
    p1 = random.choice([35, 45, 65, 75])
    q1 = random.choice([15, 20, 25])
    x1 = randint(6, 25) * 10
    c1 = Decimal((p1 - q1) * x1) / Decimal(100)

    r2 = random.choice([15, 20, 25, 40])
    x2 = randint(4, 20) * 20
    d2 = Decimal((100 + r2) * x2) / Decimal(100)

    noidungcauhoi = (
        'Tìm $x$, biết:\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item $%d\\%% \\cdot x - %d\\%% \\cdot x = %s$;\n'
        '\\item $x + %d\\%% \\cdot x = %s$.\n'
        '\\end{enumEX}'
    ) % (p1, q1, _fmt_dec(c1), r2, _fmt_dec(d2))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đặt $x$ làm thừa số chung:\\\\\n'
        '$(%d\\%% - %d\\%%) \\cdot x = %s \\Rightarrow %d\\%% \\cdot x = %s$.\\\\\n'
        'Suy ra $x = %s : \\dfrac{%d}{100} = %d$.\n'
        '\\item Ta viết $x = 100\\%% \\cdot x$, nên:\\\\\n'
        '$(100\\%% + %d\\%%) \\cdot x = %s \\Rightarrow %d\\%% \\cdot x = %s$.\\\\\n'
        'Suy ra $x = %s : \\dfrac{%d}{100} = %d$.\n'
        '\\end{enumEX}'
    ) % (
        p1, q1, _fmt_dec(c1), p1 - q1, _fmt_dec(c1), _fmt_dec(c1), p1 - q1, x1,
        r2, _fmt_dec(d2), 100 + r2, _fmt_dec(d2), _fmt_dec(d2), 100 + r2, x2
    )
    return _p4_wrap(noidungcauhoi, loigiai)
