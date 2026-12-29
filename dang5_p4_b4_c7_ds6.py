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

def bt_dang5_p4_b4_c7_ds6(self):
    # Dạng 5: Tìm hai số biết tỉ số phần trăm và hiệu giữa chúng, sau đó tính tỉ số phần trăm với tổng
    m = random.choice([40, 60, 75, 80])
    f = Fraction(m, 100)
    k = randint(6, 20)
    b = f.denominator * k
    a = f.numerator * k
    diff = b - a
    S = a + b
    pct_aS = _round_dec(Decimal(a * 100) / Decimal(S), '0.1')
    pct_bS = Decimal(100) - pct_aS

    noidungcauhoi = (
        'Cho hai số dương $a$ và $b$ biết $a$ bằng $%d\\%%$ của $b$ và hiệu $b - a = %d$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm hai số $a$ và $b$.\n'
        '\\item Tính tỉ số phần trăm của mỗi số $a$ và $b$ so với tổng $(a + b)$ (làm tròn đến hàng phần mười).\n'
        '\\end{enumEX}'
    ) % (m, diff)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $a = %d\\%% \\cdot b$ và $b = 100\\%% \\cdot b$ nên hiệu $b - a = (100\\%% - %d\\%%) \\cdot b = %d\\%% \\cdot b$.\\\\\n'
        'Do đó $b = %d : \\dfrac{%d}{100} = %d$, suy ra $a = %d - %d = %d$.\n'
        '\\item Tổng hai số là $a + b = %d + %d = %d$.\\\\\n'
        'Tỉ số phần trăm của $a$ so với $(a + b)$ là $\\dfrac{%d}{%d} \\cdot 100\\%% \\approx %s\\%%$.\\\\\n'
        'Tỉ số phần trăm của $b$ so với $(a + b)$ là $100\\%% - %s\\%% = %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (
        m, m, 100 - m, diff, 100 - m, b, b, diff, a,
        a, b, S, a, S, _fmt_dec(pct_aS), _fmt_dec(pct_aS), _fmt_dec(pct_bS)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
