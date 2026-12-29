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

def bt_dang14_p4_b4_c7_ds6(self):
    # Dạng 14: Thay đổi hai số có tỉ số cho trước theo tỉ lệ phần trăm và tìm hai số ban đầu
    p, q = random.choice([(3, 4), (2, 5), (3, 5), (4, 5)])
    m = random.choice([20, 25, 40])
    n = random.choice([10, 20, 25])
    k = randint(10, 25)
    a = p * k
    b = q * k
    a_new = Decimal(a * (100 + m)) / Decimal(100)
    b_new = Decimal(b * (100 + n)) / Decimal(100)
    while a_new != int(a_new) or b_new != int(b_new):
        k += 1
        a = p * k
        b = q * k
        a_new = Decimal(a * (100 + m)) / Decimal(100)
        b_new = Decimal(b * (100 + n)) / Decimal(100)

    f_new = Fraction(int(a_new), int(b_new))
    pct_new = _round_dec(Decimal(int(a_new) * 100) / Decimal(int(b_new)), '0.1')
    S = int(a_new + b_new)

    noidungcauhoi = (
        'Cho hai số dương $a$ và $b$ có tỉ số $\\dfrac{a}{b} = \\dfrac{%d}{%d}$. Người ta tăng $a$ thêm $%d\\%%$ để được số $a\'$ và tăng $b$ thêm $%d\\%%$ để được số $b\'$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính tỉ số tối giản của $a\'$ và $b\'$, rồi viết dưới dạng tỉ số phần trăm (làm tròn đến hàng phần mười).\n'
        '\\item Biết tổng $a\' + b\' = %d$. Tìm hai số $a$ và $b$ ban đầu.\n'
        '\\end{enumEX}'
    ) % (p, q, m, n, S)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Ta có $a\' = a \\cdot \\dfrac{%d}{100}$ và $b\' = b \\cdot \\dfrac{%d}{100}$.\\\\\n'
        'Do đó tỉ số $\\dfrac{a\'}{b\'} = \\dfrac{a}{b} \\cdot \\dfrac{%d}{%d} = \\dfrac{%d}{%d} \\cdot \\dfrac{%d}{%d} = %s$.\\\\\n'
        'Tỉ số phần trăm của $a\'$ so với $b\'$ là $%s \\cdot 100\\%% \\approx %s\\%%$.\n'
        '\\item Vì $\\dfrac{a\'}{b\'} = %s$ và $a\' + b\' = %d$ nên tổng số phần bằng nhau là $%d + %d = %d$.\\\\\n'
        'Suy ra $a\' = \\dfrac{%d}{%d} \\cdot %d = %d$ và $b\' = %d - %d = %d$.\\\\\n'
        'Vậy $a = %d : \\dfrac{%d}{100} = %d$ và $b = %d : \\dfrac{%d}{100} = %d$.\n'
        '\\end{enumEX}'
    ) % (
        100 + m, 100 + n, 100 + m, 100 + n, p, q, 100 + m, 100 + n, _fmt_frac(f_new),
        _fmt_frac(f_new), _fmt_dec(pct_new),
        _fmt_frac(f_new), S, f_new.numerator, f_new.denominator, f_new.numerator + f_new.denominator,
        S, f_new.numerator + f_new.denominator, f_new.numerator, int(a_new), S, int(a_new), int(b_new),
        int(a_new), 100 + m, a, int(b_new), 100 + n, b
    )
    return _p4_wrap(noidungcauhoi, loigiai)
