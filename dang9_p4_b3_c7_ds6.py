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

def bt_dang9_p4_b3_c7_ds6(self):
    # Dạng 9: Giải phương trình thập phân tìm x và so sánh sai số khi làm tròn đến hàng phần mười và hàng phần trăm
    while True:
        a = random.choice([Decimal('0.3'), Decimal('0.6'), Decimal('0.7'), Decimal('0.9')])
        b = Decimal('%d.%d' % (randint(2, 8), randint(1, 9)))
        c = Decimal('%d.%d' % (randint(5, 14), randint(1, 9)))
        num = c + b
        if (num * 10) % (a * 10) != 0:
            break

    f_num = int(num * 10)
    f_den = int(a * 10)
    frac_x = Fraction(f_num, f_den)
    x_dec = Decimal(frac_x.numerator) / Decimal(frac_x.denominator)
    x1 = _round_dec(x_dec, '0.1')
    x2 = _round_dec(x_dec, '0.01')
    err1 = abs(x_dec - x1)
    err2 = abs(x_dec - x2)

    sa, sb, sc = _fmt_dec_fixed(a, 1), _fmt_dec_fixed(b, 1), _fmt_dec_fixed(c, 1)
    noidungcauhoi = (
        'Cho phương trình $%s \\cdot x - %s = %s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm giá trị chính xác của $x$ dưới dạng phân số tối giản và viết giá trị của $x$ đến $4$ chữ số ở phần thập phân.\n'
        '\\item Gọi $x_1, x_2$ lần lượt là kết quả làm tròn của $x$ đến hàng phần mười và hàng phần trăm. So sánh độ lệch giữa $x_1$ và $x_2$ so với giá trị gần đúng ở câu a).\n'
        '\\end{enumEX}'
    ) % (sa, sb, sc)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Ta có: $%s \\cdot x = %s + %s = %s$.\\\\\n'
        'Suy ra $x = %s : %s = \\dfrac{%d}{%d} \\approx %s$.\n'
        '\\item Làm tròn giá trị $x \\approx %s$:\\\\\n'
        '- Đến hàng phần mười: $x_1 = %s$, độ lệch xấp xỉ $|%s - %s| = %s$.\\\\\n'
        '- Đến hàng phần trăm: $x_2 = %s$, độ lệch xấp xỉ $|%s - %s| = %s$.\\\\\n'
        'Vì $%s < %s$ nên làm tròn đến hàng phần trăm cho kết quả sát với giá trị đúng của $x$ hơn.\n'
        '\\end{enumEX}'
    ) % (
        sa, sc, sb, _fmt_dec_exact(num), _fmt_dec_exact(num), sa, frac_x.numerator, frac_x.denominator, _fmt_dec_fixed(x_dec, 4),
        _fmt_dec_fixed(x_dec, 4),
        _fmt_dec_fixed(x1, 1), _fmt_dec_fixed(x_dec, 4), _fmt_dec_fixed(x1, 1), _fmt_dec_fixed(_round_dec(err1, '0.0001'), 4),
        _fmt_dec_fixed(x2, 2), _fmt_dec_fixed(x_dec, 4), _fmt_dec_fixed(x2, 2), _fmt_dec_fixed(_round_dec(err2, '0.0001'), 4),
        _fmt_dec_fixed(_round_dec(err2, '0.0001'), 4), _fmt_dec_fixed(_round_dec(err1, '0.0001'), 4)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
