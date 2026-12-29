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


def _fmt_dec_exact(val):
    d = val if isinstance(val, Decimal) else Decimal(str(val))
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    if '.' in s:
        ip, fp = s.split('.')
        return _fmt_int_sep(int(ip)) + ',' + fp if not ip.startswith('-') else '-' + _fmt_int_sep(abs(int(ip))) + ',' + fp
    return _fmt_int_sep(int(s))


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
    res = abs(d).quantize(q, rounding=ROUND_HALF_UP)
    if d < 0 and res != 0:
        res = -res
    return res


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang12_p4_b3_c7_ds6(self):
    # Dạng 12: Chuỗi phép tính sơ đồ khối 3 bước và so sánh sai lệch khi làm tròn đầu vào (TikZ cố định tọa độ)
    while True:
        x0 = Decimal('%d.%d%d' % (randint(4, 11), random.choice([2, 3, 4, 6, 7]), randint(2, 8)))
        k = Decimal('%d.%d' % (randint(2, 4), randint(2, 8)))
        b = Decimal('%d.%d' % (randint(1, 5), randint(1, 9)))
        m = random.choice([Decimal('3'), Decimal('6'), Decimal('7')])
        step1 = x0 * k
        step2 = step1 + b
        out_exact = step2 / m
        if ((step2 * 1000) % m) != 0:
            break

    r_out = _round_dec(out_exact, '0.01')
    rx0 = _round_dec(x0, '1')
    step1_est = rx0 * k
    step2_est = step1_est + b
    out_est = step2_est / m
    r_out_est = _round_dec(out_est, '0.01')
    diff_out = abs(r_out - r_out_est)

    sx0, sk, sb, sm = _fmt_dec_fixed(x0, 2), _fmt_dec_fixed(k, 1), _fmt_dec_fixed(b, 1), _fmt_dec_fixed(m, 0)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\node[draw, line width=1pt, minimum width=1.6cm, minimum height=0.8cm] (A) at (0,0) {$%s$};\n'
        '\\node[draw, line width=1pt, minimum width=1.6cm, minimum height=0.8cm] (B) at (3.2,0) {\\textbf{?}};\n'
        '\\node[draw, line width=1pt, minimum width=1.6cm, minimum height=0.8cm] (C) at (6.4,0) {\\textbf{?}};\n'
        '\\node[draw, line width=1pt, minimum width=1.6cm, minimum height=0.8cm] (D) at (9.6,0) {\\textbf{?}};\n'
        '\\draw[line width=1pt, ->] (A) -- (B) node[midway, above] {$\\cdot %s$};\n'
        '\\draw[line width=1pt, ->] (B) -- (C) node[midway, above] {$+ %s$};\n'
        '\\draw[line width=1pt, ->] (C) -- (D) node[midway, above] {$: %s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (sx0, sk, sb, sm)

    noidungcauhoi = (
        'Cho sơ đồ tính toán sau:\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Thực hiện lần lượt các phép tính theo sơ đồ để tìm các giá trị ở ba ô trống và làm tròn kết quả cuối cùng đến hàng phần trăm.\n'
        '\\item Nếu ngay từ ô xuất phát ta làm tròn số $%s$ đến hàng đơn vị rồi mới thực hiện ba phép tính theo sơ đồ và làm tròn kết quả cuối cùng đến hàng phần trăm thì hai kết quả cuối cùng chênh lệch nhau bao nhiêu?\n'
        '\\end{enumEX}'
    ) % (tikz, sx0)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Thực hiện lần lượt từ trái sang phải:\\\\\n'
        '- Ô thứ hai: $%s \\cdot %s = %s$.\\\\\n'
        '- Ô thứ ba: $%s + %s = %s$.\\\\\n'
        '- Ô cuối cùng: $%s : %s = %s\\ldots$, làm tròn đến hàng phần trăm được $%s$.\n'
        '\\item Làm tròn $%s$ đến hàng đơn vị được $%s$. Thực hiện theo sơ đồ mới:\\\\\n'
        '$%s \\cdot %s = %s$;\\quad $%s + %s = %s$;\\quad $%s : %s = %s\\ldots \\approx %s$.\\\\\n'
        'Độ chênh lệch giữa hai kết quả cuối cùng là $|%s - %s| = %s$.\n'
        '\\end{enumEX}'
    ) % (
        sx0, sk, _fmt_dec_exact(step1),
        _fmt_dec_exact(step1), sb, _fmt_dec_exact(step2),
        _fmt_dec_exact(step2), sm, _fmt_dec_fixed(out_exact, 4), _fmt_dec_fixed(r_out, 2),
        sx0, _fmt_dec_fixed(rx0, 0),
        _fmt_dec_fixed(rx0, 0), sk, _fmt_dec_exact(step1_est),
        _fmt_dec_exact(step1_est), sb, _fmt_dec_exact(step2_est),
        _fmt_dec_exact(step2_est), sm, _fmt_dec_fixed(out_est, 4), _fmt_dec_fixed(r_out_est, 2),
        _fmt_dec_fixed(r_out, 2), _fmt_dec_fixed(r_out_est, 2), _fmt_dec_fixed(diff_out, 2)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
