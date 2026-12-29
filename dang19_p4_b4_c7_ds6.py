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

def bt_dang19_p4_b4_c7_ds6(self):
    # Dạng 19 (Thực tế + TikZ): Bể nước hình hộp chữ nhật và tính lượng nước bơm theo phần trăm thể tích
    a = Decimal(random.choice(['2.5', '3.0', '3.2']))
    b = Decimal(random.choice(['1.5', '2.0']))
    c = Decimal(random.choice(['1.6', '1.8', '2.0']))
    p_cur = random.choice([25, 30, 35])
    q_tar = random.choice([80, 85, 90])
    rate_lpm = random.choice([45, 50, 60])

    V_m3 = a * b * c
    V_lit = V_m3 * Decimal(1000)
    cur_m3 = (V_m3 * Decimal(p_cur)) / Decimal(100)
    cur_lit = cur_m3 * Decimal(1000)
    need_pct = q_tar - p_cur
    need_lit = (V_lit * Decimal(need_pct)) / Decimal(100)
    time_min = _round_dec(need_lit / Decimal(rate_lpm), '0.1')

    sa, sb, sc = _fmt_dec(a), _fmt_dec(b), _fmt_dec(c)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (3.6,2.0);\n'
        '\\draw[line width=1pt] (0,2.0) -- (1.0,2.7) -- (4.6,2.7) -- (3.6,2.0);\n'
        '\\draw[line width=1pt] (4.6,2.7) -- (4.6,0.7) -- (3.6,0);\n'
        '\\draw[line width=1pt, dashed] (0,0) -- (1.0,0.7) -- (1.0,2.7);\n'
        '\\draw[line width=1pt, dashed] (1.0,0.7) -- (4.6,0.7);\n'
        '\\draw[line width=1pt] (0,0.7) -- (3.6,0.7) -- (4.6,1.4);\n'
        '\\node[below=3pt] at (1.8,0) {$%s\\text{ m}$};\n'
        '\\node[below right] at (4.1,0.35) {$%s\\text{ m}$};\n'
        '\\node[left=3pt] at (0,1.0) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (sa, sb, sc)

    noidungcauhoi = (
        'Một bể nước dạng hình hộp chữ nhật có kích thước lòng bể là dài $%s\\text{ m}$, rộng $%s\\text{ m}$ và cao $%s\\text{ m}$ (xem hình vẽ). Hiện tại lượng nước trong bể đang chiếm $%d\\%%$ thể tích bể.\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính thể tích của bể nước và lượng nước hiện có trong bể (tính theo mét khối và lít, biết $1\\text{ m}^3 = 1\\,000$ lít).\n'
        '\\item Người ta mở một vòi bơm nước vào bể với lưu lượng $%d$ lít/phút. Cần bơm thêm bao nhiêu lít nước để lượng nước trong bể đạt $%d\\%%$ thể tích của bể và mất khoảng bao nhiêu phút (làm tròn thời gian đến hàng phần mười phút)?\n'
        '\\end{enumEX}'
    ) % (sa, sb, sc, p_cur, tikz, rate_lpm, q_tar)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Thể tích của bể là $V = %s \\cdot %s \\cdot %s = %s\\text{ (m}^3\\text{)} = %s$ (lít).\\\\\n'
        'Lượng nước hiện có trong bể là $%s \\cdot \\dfrac{%d}{100} = %s\\text{ (m}^3\\text{)} = %s$ (lít).\n'
        '\\item Phần thể tích cần bơm thêm chiếm $%d\\%% - %d\\%% = %d\\%%$ thể tích bể, tương ứng với:\\\\\n'
        '$%s \\cdot \\dfrac{%d}{100} = %s$ (lít).\\\\\n'
        'Thời gian cần bơm là $%s : %d \\approx %s$ (phút).\n'
        '\\end{enumEX}'
    ) % (
        sa, sb, sc, _fmt_dec(V_m3), _fmt_dec(V_lit),
        _fmt_dec(V_m3), p_cur, _fmt_dec(cur_m3), _fmt_dec(cur_lit),
        q_tar, p_cur, need_pct, _fmt_dec(V_lit), need_pct, _fmt_dec(need_lit),
        _fmt_dec(need_lit), rate_lpm, _fmt_dec(time_min)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
