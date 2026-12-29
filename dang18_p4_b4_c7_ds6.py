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

def bt_dang18_p4_b4_c7_ds6(self):
    # Dạng 18 (Thực tế): Gửi tiết kiệm ngân hàng hai năm liên tiếp (lãi nhập gốc)
    P = Decimal(random.choice([200, 300, 400, 500]))
    r = Decimal(random.choice(['6.5', '7.2', '7.5', '8.0']))
    int1 = (P * r) / Decimal(100)
    tot1 = P + int1
    int2 = (tot1 * r) / Decimal(100)
    tot2 = tot1 + int2
    r_tot2 = _round_dec(tot2, '0.01')

    noidungcauhoi = (
        'Bác Minh gửi $%s$ triệu đồng vào ngân hàng với kì hạn $1$ năm, lãi suất $%s\\%%/\\text{năm}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số tiền lãi và tổng số tiền cả vốn lẫn lãi bác Minh có được sau hết năm thứ nhất.\n'
        '\\item Giả sử bác Minh không rút tiền ra mà gửi tiếp toàn bộ số tiền ở cuối năm thứ nhất sang năm thứ hai với cùng lãi suất $%s\\%%/\\text{năm}$. Tính tổng số tiền bác Minh nhận được sau hai năm (làm tròn kết quả đến hàng phần trăm triệu đồng).\n'
        '\\end{enumEX}'
    ) % (_fmt_dec(P), _fmt_dec(r), _fmt_dec(r))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tiền lãi năm thứ nhất là: $%s \\cdot \\dfrac{%s}{100} = %s$ (triệu đồng).\\\\\n'
        'Tổng số tiền sau năm thứ nhất là: $%s + %s = %s$ (triệu đồng).\n'
        '\\item Tiền lãi năm thứ hai tính trên số vốn $%s$ triệu đồng là: $%s \\cdot \\dfrac{%s}{100} = %s$ (triệu đồng).\\\\\n'
        'Tổng số tiền nhận được sau hai năm là: $%s + %s = %s \\approx %s$ (triệu đồng).\n'
        '\\end{enumEX}'
    ) % (
        _fmt_dec(P), _fmt_dec(r), _fmt_dec(int1),
        _fmt_dec(P), _fmt_dec(int1), _fmt_dec(tot1),
        _fmt_dec(tot1), _fmt_dec(tot1), _fmt_dec(r), _fmt_dec(int2),
        _fmt_dec(tot1), _fmt_dec(int2), _fmt_dec(tot2), _fmt_dec_fixed(r_tot2, 2)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
