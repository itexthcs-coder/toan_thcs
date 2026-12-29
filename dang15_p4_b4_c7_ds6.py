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

def bt_dang15_p4_b4_c7_ds6(self):
    # Dạng 15: Đọc biểu đồ cột kép qua hai giai đoạn và phân tích phần trăm tăng/giảm (TikZ cố định tọa độ)
    x1 = random.choice([40, 50, 80])
    x2 = x1 + random.choice([15, 20, 30])
    y1 = random.choice([50, 60, 80])
    y2 = y1 - random.choice([10, 12, 15])
    pct_x = _round_dec(Decimal((x2 - x1) * 100) / Decimal(x1), '0.1')
    pct_y = _round_dec(Decimal((y1 - y2) * 100) / Decimal(y1), '0.1')
    tot1 = x1 + y1
    tot2 = x2 + y2
    pct_tot = _round_dec(Decimal(tot2 * 100) / Decimal(tot1), '0.1')

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (0,0) -- (6.8,0);\n'
        '\\draw[line width=1pt, ->] (0,0) -- (0,3.4);\n'
        '\\draw[line width=1pt] (0.6,0) rectangle (1.7,2.0);\n'
        '\\draw[line width=1pt] (1.7,0) rectangle (2.8,2.8);\n'
        '\\draw[line width=1pt] (3.8,0) rectangle (4.9,2.5);\n'
        '\\draw[line width=1pt] (4.9,0) rectangle (6.0,1.8);\n'
        '\\node[above] at (1.15,2.0) {$%d$};\n'
        '\\node[above] at (2.25,2.8) {$%d$};\n'
        '\\node[above] at (4.35,2.5) {$%d$};\n'
        '\\node[above] at (5.45,1.8) {$%d$};\n'
        '\\node[below] at (1.15,-0.05) {GĐ I};\n'
        '\\node[below] at (2.25,-0.05) {GĐ II};\n'
        '\\node[below] at (4.35,-0.05) {GĐ I};\n'
        '\\node[below] at (5.45,-0.05) {GĐ II};\n'
        '\\node[below] at (1.7,-0.55) {Đại lượng $X$};\n'
        '\\node[below] at (4.9,-0.55) {Đại lượng $Y$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (x1, x2, y1, y2)

    noidungcauhoi = (
        'Cho biểu đồ cột kép biểu diễn giá trị của hai đại lượng $X$ và $Y$ qua hai giai đoạn (GĐ I và GĐ II):\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính tỉ số phần trăm tăng thêm của $X$ và tỉ số phần trăm giảm đi của $Y$ từ giai đoạn I sang giai đoạn II (làm tròn đến hàng phần mười).\n'
        '\\item Tính tỉ số phần trăm của tổng $(X + Y)$ ở giai đoạn II so với tổng $(X + Y)$ ở giai đoạn I (làm tròn đến hàng phần mười).\n'
        '\\end{enumEX}'
    ) % tikz

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Từ giai đoạn I sang giai đoạn II:\\\\\n'
        '- Đại lượng $X$ tăng $%d - %d = %d$, ứng với $\\dfrac{%d}{%d} \\cdot 100\\%% \\approx %s\\%%$.\\\\\n'
        '- Đại lượng $Y$ giảm $%d - %d = %d$, ứng với $\\dfrac{%d}{%d} \\cdot 100\\%% \\approx %s\\%%$.\n'
        '\\item Tổng ở giai đoạn I là $%d + %d = %d$; tổng ở giai đoạn II là $%d + %d = %d$.\\\\\n'
        'Tỉ số phần trăm cần tìm là $\\dfrac{%d}{%d} \\cdot 100\\%% \\approx %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (
        x2, x1, x2 - x1, x2 - x1, x1, _fmt_dec(pct_x),
        y1, y2, y1 - y2, y1 - y2, y1, _fmt_dec(pct_y),
        x1, y1, tot1, x2, y2, tot2, tot2, tot1, _fmt_dec(pct_tot)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
