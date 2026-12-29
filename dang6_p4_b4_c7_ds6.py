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

def bt_dang6_p4_b4_c7_ds6(self):
    # Dạng 6: Chứng minh phần trăm thay đổi không phụ thuộc số ban đầu khi tăng p% rồi giảm q%
    p = random.choice([10, 20, 25, 30])
    q = random.choice([10, 20, 25])
    while p == q and p == 0:
        q = 10
    factor = Decimal((100 + p) * (100 - q)) / Decimal(100)  # percent of a
    a0 = Decimal(random.choice([200, 400, 500, 800]))
    final_val = (a0 * factor) / Decimal(100)
    change = factor - Decimal(100)
    if change > 0:
        res_txt = 'tăng $%s\\%%$' % _fmt_dec(change)
    elif change < 0:
        res_txt = 'giảm $%s\\%%$' % _fmt_dec(-change)
    else:
        res_txt = 'không thay đổi (bằng $100\\%$ của $a$)'

    noidungcauhoi = (
        'Cho một số dương $a$ tùy ý. Người ta tăng $a$ thêm $%d\\%%$ của nó để được số $b$, sau đó giảm $b$ đi $%d\\%%$ của $b$ để được số $c$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Biểu diễn $c$ theo $a$ để chứng tỏ tỉ số phần trăm của $c$ so với $a$ không phụ thuộc vào giá trị của $a$, từ đó cho biết $c$ tăng hay giảm bao nhiêu phần trăm so với $a$.\n'
        '\\item Áp dụng tính giá trị của $c$ khi $a = %s$.\n'
        '\\end{enumEX}'
    ) % (p, q, _fmt_dec(a0))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Sau khi tăng $%d\\%%$ của $a$, ta có $b = a \\cdot \\dfrac{100 + %d}{100} = a \\cdot \\dfrac{%d}{100}$.\\\\\n'
        'Sau khi giảm $%d\\%%$ của $b$, ta có $c = b \\cdot \\dfrac{100 - %d}{100} = a \\cdot \\dfrac{%d}{100} \\cdot \\dfrac{%d}{100} = a \\cdot \\dfrac{%s}{100}$.\\\\\n'
        'Vậy tỉ số phần trăm của $c$ so với $a$ luôn bằng $\\dfrac{c}{a} \\cdot 100\\%% = %s\\%%$ (không phụ thuộc vào $a$), tức là $c$ %s so với $a$.\n'
        '\\item Khi $a = %s$, giá trị của $c$ là $%s \\cdot \\dfrac{%s}{100} = %s$.\n'
        '\\end{enumEX}'
    ) % (
        p, p, 100 + p, q, q, 100 + p, 100 - q, _fmt_dec(factor),
        _fmt_dec(factor), res_txt,
        _fmt_dec(a0), _fmt_dec(a0), _fmt_dec(factor), _fmt_dec(final_val)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
