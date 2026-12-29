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

def bt_dang20_p4_b4_c7_ds6(self):
    # Dạng 20 (Thực tế + TikZ): Bản đồ khu đất tỉ lệ xích và tính tỉ số phần trăm diện tích xây dựng
    d1_cm = Decimal(random.choice(['4.5', '5.0', '6.0']))
    d2_cm = Decimal(random.choice(['3.0', '3.5', '4.0']))
    scale = random.choice([1000, 2000])
    L_m = (d1_cm * Decimal(scale)) / Decimal(100)
    W_m = (d2_cm * Decimal(scale)) / Decimal(100)
    S_m2 = L_m * W_m
    p_house = Decimal(random.choice([30, 35, 40]))
    S_house = (S_m2 * p_house) / Decimal(100)
    yard_m2 = Decimal(random.choice([150, 240, 300]))
    while yard_m2 >= (S_m2 - S_house):
        yard_m2 -= Decimal(50)
    S_tree = S_m2 - S_house - yard_m2
    pct_tree = _round_dec((S_tree * Decimal(100)) / S_m2, '0.1')

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (4.8,2.8);\n'
        '\\node[below=3pt] at (2.4,0) {$%s\\text{ cm}$};\n'
        '\\node[left=3pt] at (0,1.4) {$%s\\text{ cm}$};\n'
        '\\node at (2.4,1.4) {Tỉ lệ $1 : %s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (_fmt_dec(d1_cm), _fmt_dec(d2_cm), _fmt_int_sep(scale))

    noidungcauhoi = (
        'Trên bản đồ tỉ lệ xích $1 : %s$, một khu đất hình chữ nhật có chiều dài $%s\\text{ cm}$ và chiều rộng $%s\\text{ cm}$ (xem hình vẽ).\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính chiều dài, chiều rộng thực tế (tính bằng mét) và diện tích thực tế (tính bằng mét vuông) của khu đất đó.\n'
        '\\item Người ta dùng $%s\\%%$ diện tích khu đất để xây nhà, dùng $%s\\text{ m}^2$ làm sân chơi và phần diện tích còn lại trồng cây xanh. Tính diện tích phần đất trồng cây xanh và cho biết nó chiếm khoảng bao nhiêu phần trăm tổng diện tích khu đất (làm tròn đến hàng phần mười)?\n'
        '\\end{enumEX}'
    ) % (_fmt_int_sep(scale), _fmt_dec(d1_cm), _fmt_dec(d2_cm), tikz, _fmt_dec(p_house), _fmt_dec(yard_m2))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chiều dài thực tế của khu đất là: $%s \\cdot %s = %s\\text{ (cm)} = %s\\text{ (m)}$.\\\\\n'
        'Chiều rộng thực tế của khu đất là: $%s \\cdot %s = %s\\text{ (cm)} = %s\\text{ (m)}$.\\\\\n'
        'Diện tích thực tế của khu đất là: $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\n'
        '\\item Diện tích phần đất xây nhà là: $%s \\cdot \\dfrac{%s}{100} = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        'Diện tích phần đất trồng cây xanh là: $%s - %s - %s = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        'Tỉ số phần trăm diện tích trồng cây xanh so với cả khu đất là: $\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%%$.\n'
        '\\end{enumEX}'
    ) % (
        _fmt_dec(d1_cm), _fmt_int_sep(scale), _fmt_dec(d1_cm * Decimal(scale)), _fmt_dec(L_m),
        _fmt_dec(d2_cm), _fmt_int_sep(scale), _fmt_dec(d2_cm * Decimal(scale)), _fmt_dec(W_m),
        _fmt_dec(L_m), _fmt_dec(W_m), _fmt_dec(S_m2),
        _fmt_dec(S_m2), _fmt_dec(p_house), _fmt_dec(S_house),
        _fmt_dec(S_m2), _fmt_dec(S_house), _fmt_dec(yard_m2), _fmt_dec(S_tree),
        _fmt_dec(S_tree), _fmt_dec(S_m2), _fmt_dec(pct_tree)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
