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

def bt_dang12_p4_b4_c7_ds6(self):
    # Dạng 12: Sơ đồ chuỗi phép tính phần trăm xuôi và ngược (TikZ cố định tọa độ)
    p = random.choice([20, 25, 50])
    q = random.choice([10, 20, 25])
    d = random.choice([15, 25, 30, 45])
    x0 = random.choice([200, 300, 400, 500])
    s1 = Decimal(x0 * (100 + p)) / Decimal(100)
    s2 = s1 * Decimal(100 - q) / Decimal(100)
    y0 = s2 + Decimal(d)

    x1 = random.choice([100, 200, 400])
    if x1 == x0:
        x1 += 100
    y1 = (Decimal(x1 * (100 + p) * (100 - q)) / Decimal(10000)) + Decimal(d)
    s2_rev = y1 - Decimal(d)
    s1_rev = (s2_rev * Decimal(100)) / Decimal(100 - q)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\node[draw, line width=1pt, minimum width=1.4cm, minimum height=0.8cm] (A) at (0,0) {$x$};\n'
        '\\node[draw, line width=1pt, minimum width=1.4cm, minimum height=0.8cm] (B) at (3.2,0) {\\textbf{?}};\n'
        '\\node[draw, line width=1pt, minimum width=1.4cm, minimum height=0.8cm] (C) at (6.4,0) {\\textbf{?}};\n'
        '\\node[draw, line width=1pt, minimum width=1.4cm, minimum height=0.8cm] (D) at (9.6,0) {$Y$};\n'
        '\\draw[line width=1pt, ->] (A) -- (B) node[midway, above] {Tăng $%d\\%%$};\n'
        '\\draw[line width=1pt, ->] (B) -- (C) node[midway, above] {Giảm $%d\\%%$};\n'
        '\\draw[line width=1pt, ->] (C) -- (D) node[midway, above] {$+ %d$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (p, q, d)

    noidungcauhoi = (
        'Cho sơ đồ phép tính theo thứ tự từ trái sang phải:\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Cho số ban đầu $x = %d$. Hãy điền các giá trị vào hai ô trống và tìm kết quả cuối $Y$.\n'
        '\\item Ngược lại, nếu kết quả cuối cùng thu được là $Y = %s$ thì số ban đầu $x$ bằng bao nhiêu?\n'
        '\\end{enumEX}'
    ) % (tikz, x0, _fmt_dec(y1))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Với $x = %d$, tính từ trái sang phải:\\\\\n'
        '- Ô thứ hai (tăng $%d\\%%$): $%d \\cdot \\dfrac{%d}{100} = %s$.\\\\\n'
        '- Ô thứ ba (giảm $%d\\%%$): $%s \\cdot \\dfrac{%d}{100} = %s$.\\\\\n'
        '- Kết quả cuối: $Y = %s + %d = %s$.\n'
        '\\item Tính ngược từ kết quả $Y = %s$:\\\\\n'
        '- Ô thứ ba: $%s - %d = %s$.\\\\\n'
        '- Ô thứ hai: $%s : \\dfrac{%d}{100} = %s$.\\\\\n'
        '- Số ban đầu: $x = %s : \\dfrac{%d}{100} = %d$.\n'
        '\\end{enumEX}'
    ) % (
        x0, p, x0, 100 + p, _fmt_dec(s1), q, _fmt_dec(s1), 100 - q, _fmt_dec(s2), _fmt_dec(s2), d, _fmt_dec(y0),
        _fmt_dec(y1), _fmt_dec(y1), d, _fmt_dec(s2_rev), _fmt_dec(s2_rev), 100 - q, _fmt_dec(s1_rev), _fmt_dec(s1_rev), 100 + p, x1
    )
    return _p4_wrap(noidungcauhoi, loigiai)
