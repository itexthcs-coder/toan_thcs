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

def bt_dang10_p4_b4_c7_ds6(self):
    # Dạng 10: Sự thay đổi diện tích hình thang khi tăng hai đáy và giảm chiều cao theo phần trăm (TikZ cố định tọa độ)
    a = Decimal(random.choice([8, 10, 12]))
    b = Decimal(random.choice([14, 16, 18]))
    h = Decimal(random.choice([5, 6, 10]))
    p_inc = Decimal(random.choice([10, 20, 25]))
    q_dec = Decimal(random.choice([10, 20]))

    S_old = ((a + b) * h) / Decimal(2)
    a_new = a * (Decimal(100) + p_inc) / Decimal(100)
    b_new = b * (Decimal(100) + p_inc) / Decimal(100)
    h_new = h * (Decimal(100) - q_dec) / Decimal(100)
    S_new = ((a_new + b_new) * h_new) / Decimal(2)
    while S_new == S_old:
        p_inc += Decimal(10)
        a_new = a * (Decimal(100) + p_inc) / Decimal(100)
        b_new = b * (Decimal(100) + p_inc) / Decimal(100)
        S_new = ((a_new + b_new) * h_new) / Decimal(2)

    diff = S_new - S_old
    pct_S = (diff * Decimal(100)) / S_old
    if diff > 0:
        change_txt = 'tăng $%s\\%%$' % _fmt_dec(pct_S)
    else:
        change_txt = 'giảm $%s\\%%$' % _fmt_dec(-pct_S)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.0,2.2);\n'
        '\\coordinate (B) at (4.0,2.2);\n'
        '\\coordinate (C) at (5.4,0);\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (H) at (1.0,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (A)--(H);\n'
        '\\node[above] at (2.5,2.2) {$a = %s\\text{ cm}$};\n'
        '\\node[below] at (2.7,0) {$b = %s\\text{ cm}$};\n'
        '\\node[right] at (1.0,1.1) {$h = %s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (_fmt_dec(a), _fmt_dec(b), _fmt_dec(h))

    noidungcauhoi = (
        'Cho hình thang $ABCD$ có đáy nhỏ $a = %s\\text{ cm}$, đáy lớn $b = %s\\text{ cm}$ và chiều cao $h = %s\\text{ cm}$ như hình vẽ:\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính diện tích hình thang $ABCD$ ban đầu và diện tích hình thang mới nếu tăng độ dài cả hai đáy thêm $%s\\%%$, đồng thời giảm chiều cao đi $%s\\%%$.\n'
        '\\item Hỏi diện tích hình thang mới tăng hay giảm bao nhiêu phần trăm so với diện tích hình thang ban đầu?\n'
        '\\end{enumEX}'
    ) % (_fmt_dec(a), _fmt_dec(b), _fmt_dec(h), tikz, _fmt_dec(p_inc), _fmt_dec(q_dec))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Diện tích hình thang ban đầu là $S = \\dfrac{(%s + %s) \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Độ dài mới của hai đáy và chiều cao là: $a\' = %s\\text{ cm}$; $b\' = %s\\text{ cm}$; $h\' = %s\\text{ cm}$.\\\\\n'
        'Diện tích hình thang mới là $S\' = \\dfrac{(%s + %s) \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Tỉ số phần trăm của diện tích mới so với diện tích ban đầu là $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.\\\\\n'
        'Vậy diện tích hình thang mới đã %s so với ban đầu.\n'
        '\\end{enumEX}'
    ) % (
        _fmt_dec(a), _fmt_dec(b), _fmt_dec(h), _fmt_dec(S_old),
        _fmt_dec(a_new), _fmt_dec(b_new), _fmt_dec(h_new),
        _fmt_dec(a_new), _fmt_dec(b_new), _fmt_dec(h_new), _fmt_dec(S_new),
        _fmt_dec(S_new), _fmt_dec(S_old), _fmt_dec(Decimal(100) + pct_S), change_txt
    )
    return _p4_wrap(noidungcauhoi, loigiai)
