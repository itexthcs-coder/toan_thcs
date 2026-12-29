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

def bt_dang10_p4_b3_c7_ds6(self):
    # Dạng 10: Đổi 4 phân số âm dương sang thập phân, làm tròn đến hàng phần trăm và sắp xếp
    while True:
        f1 = -Fraction(randint(5, 11), 3)
        f2 = Fraction(randint(7, 17), 6)
        f3 = -Fraction(randint(8, 19), 7)
        f4 = Fraction(randint(11, 25), 9)
        fracs = [f1, f2, f3, f4]
        if all(f.denominator > 1 for f in fracs):
            decs = [Decimal(f.numerator) / Decimal(f.denominator) for f in fracs]
            r2s = [_round_dec(d, '0.01') for d in decs]
            if len(set(r2s)) == 4:
                break

    pairs = list(zip(fracs, decs, r2s))
    sorted_pairs = sorted(pairs, key=lambda item: item[2])
    r1_top2 = [_round_dec(sorted_pairs[2][1], '0.1'), _round_dec(sorted_pairs[3][1], '0.1')]
    sum_top2 = r1_top2[0] + r1_top2[1]

    def fmt_f(f):
        if f.numerator < 0:
            return '-\\dfrac{%d}{%d}' % (-f.numerator, f.denominator)
        return '\\dfrac{%d}{%d}' % (f.numerator, f.denominator)

    s_orig = '; '.join('$%s$' % fmt_f(f) for f in fracs)
    s_sorted = ' < '.join('$%s$' % _fmt_dec_fixed(item[2], 2) for item in sorted_pairs)

    noidungcauhoi = (
        'Cho bốn phân số: %s.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Viết mỗi phân số trên dưới dạng số thập phân rồi làm tròn đến hàng phần trăm.\n'
        '\\item Sắp xếp bốn số đã làm tròn ở câu a) theo thứ tự tăng dần. Sau đó làm tròn hai số lớn nhất đến hàng phần mười và tính tổng của chúng.\n'
        '\\end{enumEX}'
    ) % s_orig

    lines_a = []
    for f, d, r2 in pairs:
        lines_a.append('$%s = %s\\ldots \\approx %s$' % (fmt_f(f), _fmt_dec_fixed(d, 4), _fmt_dec_fixed(r2, 2)))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đổi các phân số sang số thập phân và làm tròn đến hàng phần trăm:\\\\\n'
        '%s.\n'
        '\\item Sắp xếp theo thứ tự tăng dần: %s.\\\\\n'
        'Hai số lớn nhất là $%s$ và $%s$, làm tròn đến hàng phần mười lần lượt được $%s$ và $%s$.\\\\\n'
        'Tổng của chúng là: $%s + %s = %s$.\n'
        '\\end{enumEX}'
    ) % (
        '; '.join(lines_a), s_sorted,
        fmt_f(sorted_pairs[2][0]), fmt_f(sorted_pairs[3][0]),
        _fmt_dec_fixed(r1_top2[0], 1), _fmt_dec_fixed(r1_top2[1], 1),
        _fmt_dec_fixed(r1_top2[0], 1), _fmt_dec_fixed(r1_top2[1], 1), _fmt_dec_fixed(sum_top2, 1)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
