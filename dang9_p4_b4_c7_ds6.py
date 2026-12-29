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

def bt_dang9_p4_b4_c7_ds6(self):
    # Dạng 9: So sánh phần trăm tăng xuôi và phần trăm giảm ngược giữa hai số thập phân
    x_v = Decimal(random.choice(['2.5', '4.0', '5.0', '8.0']))
    pct_up = Decimal(random.choice([25, 50, 60]))
    y_v = x_v * (Decimal(100) + pct_up) / Decimal(100)
    diff = y_v - x_v
    pct_down = _round_dec((diff * Decimal(100)) / y_v, '0.1')

    sx, sy, sd = _fmt_dec(x_v), _fmt_dec(y_v), _fmt_dec(diff)
    noidungcauhoi = (
        'Cho hai số thập phân $x = %s$ và $y = %s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính xem $y$ lớn hơn $x$ bao nhiêu phần trăm (so với $x$) và $x$ nhỏ hơn $y$ bao nhiêu phần trăm (so với $y$, làm tròn đến hàng phần mười).\n'
        '\\item Giải thích vì sao hai kết quả tỉ số phần trăm ở câu a) lại khác nhau mặc dù đều so sánh cùng phần chênh lệch $(y - x)$.\n'
        '\\end{enumEX}'
    ) % (sx, sy)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Phần chênh lệch là $y - x = %s - %s = %s$.\\\\\n'
        '- Tỉ số phần trăm $y$ lớn hơn $x$ (so với $x$) là: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.\\\\\n'
        '- Tỉ số phần trăm $x$ nhỏ hơn $y$ (so với $y$) là: $\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%%$.\n'
        '\\item Hai kết quả ở câu a) khác nhau ($%s\\%% \\ne %s\\%%$) vì số làm gốc so sánh (mẫu số của tỉ số) ở hai trường hợp khác nhau: ở ý đầu ta so với $x = %s$, còn ở ý sau ta so với $y = %s$.\n'
        '\\end{enumEX}'
    ) % (sy, sx, sd, sd, sx, _fmt_dec(pct_up), sd, sy, _fmt_dec(pct_down), _fmt_dec(pct_up), _fmt_dec(pct_down), sx, sy)
    return _p4_wrap(noidungcauhoi, loigiai)
