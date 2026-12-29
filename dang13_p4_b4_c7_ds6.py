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

def bt_dang13_p4_b4_c7_ds6(self):
    # Dạng 13: Đổi phân số, hỗn số, số thập phân, tỉ số phần trăm về cùng dạng và sắp xếp giảm dần
    tu1, mau1 = random.choice([(3, 4), (7, 5), (9, 20), (13, 25)])
    whole2, tu2, mau2 = 1, random.choice([1, 3]), random.choice([4, 5])
    dec3 = Decimal('%d.%d' % (randint(0, 1), random.choice([35, 65, 85])))
    pct4 = random.choice([55, 72, 115, 145])

    v1 = Decimal(tu1 * 100) / Decimal(mau1)
    v2 = Decimal((whole2 * mau2 + tu2) * 100) / Decimal(mau2)
    v3 = dec3 * Decimal(100)
    v4 = Decimal(pct4)
    while len({v1, v2, v3, v4}) < 4:
        pct4 += 7
        v4 = Decimal(pct4)

    items = [
        ('$\\dfrac{%d}{%d}$' % (tu1, mau1), v1),
        ('$%d\\dfrac{%d}{%d}$' % (whole2, tu2, mau2), v2),
        ('$%s$' % _fmt_dec(dec3), v3),
        ('$%d\\%%$' % pct4, v4)
    ]
    sorted_items = sorted(items, key=lambda it: it[1], reverse=True)
    max_v, min_v = sorted_items[0][1], sorted_items[-1][1]
    diff_dec = (max_v - min_v) / Decimal(100)

    noidungcauhoi = (
        'Cho bốn số sau: %s.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Viết cả bốn số trên dưới dạng tỉ số phần trăm.\n'
        '\\item Sắp xếp bốn số ban đầu theo thứ tự giảm dần và tính hiệu giữa số lớn nhất và số nhỏ nhất (viết hiệu dưới dạng số thập phân).\n'
        '\\end{enumEX}'
    ) % ('; '.join(it[0] for it in items))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Quy đổi từng số sang tỉ số phần trăm:\\\\\n'
        '%s.\n'
        '\\item Sắp xếp theo thứ tự giảm dần: %s.\\\\\n'
        'Hiệu giữa số lớn nhất và số nhỏ nhất là $%s\\%% - %s\\%% = %s\\%% = %s$.\n'
        '\\end{enumEX}'
    ) % (
        '; '.join('%s $= %s\\%%$' % (it[0], _fmt_dec(it[1])) for it in items),
        ' $>$ '.join(it[0] for it in sorted_items),
        _fmt_dec(max_v), _fmt_dec(min_v), _fmt_dec(max_v - min_v), _fmt_dec(diff_dec)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
