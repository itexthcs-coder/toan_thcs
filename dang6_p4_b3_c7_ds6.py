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

def bt_dang6_p4_b3_c7_ds6(self):
    # Dạng 6: Tìm khoảng giá trị hai số tự nhiên M, N khi làm tròn đến hàng trăm và tìm hiệu cực trị
    h1 = randint(12, 35)
    h2 = h1 + randint(5, 18)
    A = h1 * 100
    B = h2 * 100
    M_min, M_max = A - 50, A + 49
    N_min, N_max = B - 50, B + 49
    diff_max = N_max - M_min
    diff_min = N_min - M_max

    noidungcauhoi = (
        'Cho hai số tự nhiên $M$ và $N$. Biết rằng khi làm tròn đến hàng trăm thì $M$ cho kết quả là $%s$ và $N$ cho kết quả là $%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm giá trị nhỏ nhất và giá trị lớn nhất có thể của mỗi số $M$ và $N$.\n'
        '\\item Tìm giá trị lớn nhất và giá trị nhỏ nhất có thể của hiệu $N - M$.\n'
        '\\end{enumEX}'
    ) % (_fmt_int_sep(A), _fmt_int_sep(B))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Để một số tự nhiên khi làm tròn đến hàng trăm được $%s$, chữ số hàng chục của số đó phải từ $5$ trở lên (nếu ở nhóm $%s$) hoặc nhỏ hơn $5$ (nếu ở nhóm $%s$). Do đó:\\\\\n'
        '$%s \\le M \\le %s$, suy ra $M$ nhỏ nhất bằng $%s$ và lớn nhất bằng $%s$.\\\\\n'
        'Tương tự, với số $N$ làm tròn đến hàng trăm được $%s$, ta có $%s \\le N \\le %s$, suy ra $N$ nhỏ nhất bằng $%s$ và lớn nhất bằng $%s$.\n'
        '\\item Tính hiệu $N - M$:\\\\\n'
        '- Hiệu $N - M$ lớn nhất khi $N$ lớn nhất và $M$ nhỏ nhất: $%s - %s = %s$.\\\\\n'
        '- Hiệu $N - M$ nhỏ nhất khi $N$ nhỏ nhất và $M$ lớn nhất: $%s - %s = %s$.\n'
        '\\end{enumEX}'
    ) % (
        _fmt_int_sep(A), _fmt_int_sep(A - 100), _fmt_int_sep(A),
        _fmt_int_sep(M_min), _fmt_int_sep(M_max), _fmt_int_sep(M_min), _fmt_int_sep(M_max),
        _fmt_int_sep(B), _fmt_int_sep(N_min), _fmt_int_sep(N_max), _fmt_int_sep(N_min), _fmt_int_sep(N_max),
        _fmt_int_sep(N_max), _fmt_int_sep(M_min), _fmt_int_sep(diff_max),
        _fmt_int_sep(N_min), _fmt_int_sep(M_max), _fmt_int_sep(diff_min)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
