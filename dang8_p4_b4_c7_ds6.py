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

def bt_dang8_p4_b4_c7_ds6(self):
    # Dạng 8: Chia tổng S thành ba phần theo tỉ số phần trăm trên tổng và trên phần còn lại
    S = random.choice([200, 400, 500, 600, 800])
    p = random.choice([20, 25, 30, 40])
    q = random.choice([25, 40, 50, 60])
    x1 = (S * p) // 100
    rem = S - x1
    x2 = (rem * q) // 100
    x3 = rem - x2
    pct_x3_S = Decimal(x3 * 100) / Decimal(S)
    pct_x3_x1 = _round_dec(Decimal(x3 * 100) / Decimal(x1), '0.1')

    noidungcauhoi = (
        'Chia số $S = %d$ thành ba phần sao cho: phần thứ nhất bằng $%d\\%%$ của $S$; phần thứ hai bằng $%d\\%%$ của phần còn lại; phần thứ ba là phần dư cuối cùng.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính giá trị của mỗi phần.\n'
        '\\item Tính tỉ số phần trăm của phần thứ ba so với $S$ và so với phần thứ nhất (làm tròn đến hàng phần mười nếu cần).\n'
        '\\end{enumEX}'
    ) % (S, p, q)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giá trị từng phần:\\\\\n'
        '- Phần thứ nhất là: $%d \\cdot \\dfrac{%d}{100} = %d$.\\\\\n'
        '- Phần còn lại sau khi trừ phần thứ nhất là: $%d - %d = %d$.\\\\\n'
        '- Phần thứ hai là: $%d \\cdot \\dfrac{%d}{100} = %d$.\\\\\n'
        '- Phần thứ ba là: $%d - %d = %d$.\n'
        '\\item Tỉ số phần trăm của phần thứ ba:\\\\\n'
        '- So với $S$: $\\dfrac{%d}{%d} \\cdot 100\\%% = %s\\%%$.\\\\\n'
        '- So với phần thứ nhất: $\\dfrac{%d}{%d} \\cdot 100\\%% \\approx %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (
        S, p, x1, S, x1, rem, rem, q, x2, rem, x2, x3,
        x3, S, _fmt_dec(pct_x3_S), x3, x1, _fmt_dec(pct_x3_x1)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
