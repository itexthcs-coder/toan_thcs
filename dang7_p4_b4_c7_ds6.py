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

def bt_dang7_p4_b4_c7_ds6(self):
    # Dạng 7: Tìm ba số biết tỉ số phần trăm liên tiếp và hiệu giữa số lớn nhất và nhỏ nhất
    while True:
        p = random.choice([40, 50, 60, 75, 80])
        q = random.choice([50, 60, 80])
        k = randint(2, 10)
        c = 100 * k
        b = q * k
        if (p * b) % 100 == 0:
            a = (p * b) // 100
            H = c - a
            pct_ac = Decimal(p * q) / Decimal(100)
            avg = Decimal(a + b + c) / Decimal(3)
            break

    noidungcauhoi = (
        'Cho ba số dương $a, b, c$ thỏa mãn $a$ bằng $%d\\%%$ của $b$, $b$ bằng $%d\\%%$ của $c$ và hiệu $c - a = %d$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Biểu diễn $a$ theo $c$ dưới dạng tỉ số phần trăm rồi tìm ba số $a, b, c$.\n'
        '\\item Tính trung bình cộng của ba số $a, b, c$ (làm tròn đến hàng phần mười nếu có phần thập phân kéo dài).\n'
        '\\end{enumEX}'
    ) % (p, q, H)

    avg_r = _round_dec(avg, '0.1')
    avg_txt = _fmt_dec(avg) if avg == avg_r else '%s\\ldots \\approx %s' % (_fmt_dec_fixed(avg, 3), _fmt_dec(avg_r))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $a = %d\\%% \\cdot b$ và $b = %d\\%% \\cdot c$ nên $a = %d\\%% \\cdot (%d\\%% \\cdot c) = %s\\%% \\cdot c$.\\\\\n'
        'Hiệu $c - a = (100\\%% - %s\\%%) \\cdot c = %s\\%% \\cdot c$.\\\\\n'
        'Suy ra $c = %d : \\dfrac{%s}{100} = %d$, $b = %d \\cdot \\dfrac{%d}{100} = %d$, và $a = %d - %d = %d$.\n'
        '\\item Trung bình cộng của ba số là $\\dfrac{%d + %d + %d}{3} = \\dfrac{%d}{3} = %s$.\n'
        '\\end{enumEX}'
    ) % (
        p, q, p, q, _fmt_dec(pct_ac),
        _fmt_dec(pct_ac), _fmt_dec(Decimal(100) - pct_ac),
        H, _fmt_dec(Decimal(100) - pct_ac), c, c, q, b, c, H, a,
        a, b, c, a + b + c, avg_txt
    )
    return _p4_wrap(noidungcauhoi, loigiai)
