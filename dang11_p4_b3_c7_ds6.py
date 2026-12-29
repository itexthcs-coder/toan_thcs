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

def bt_dang11_p4_b3_c7_ds6(self):
    # Dạng 11: Tìm khoảng giá trị của hai số 2 chữ số thập phân và cực trị tổng, hiệu
    k1 = Decimal('%d.%d' % (randint(2, 6), randint(1, 8)))
    k2 = k1 + Decimal('%d.%d' % (randint(2, 5), randint(1, 8)))
    xmin, xmax = k1 - Decimal('0.05'), k1 + Decimal('0.04')
    ymin, ymax = k2 - Decimal('0.05'), k2 + Decimal('0.04')
    max_sum = xmax + ymax
    min_diff = ymin - xmax

    sk1, sk2 = _fmt_dec_fixed(k1, 1), _fmt_dec_fixed(k2, 1)
    noidungcauhoi = (
        'Biết $x$ và $y$ là hai số thập phân dương có đúng hai chữ số ở phần thập phân. Khi làm tròn đến hàng phần mười, $x$ cho kết quả là $%s$ và $y$ cho kết quả là $%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xác định giá trị nhỏ nhất và lớn nhất có thể của mỗi số $x$ và $y$.\n'
        '\\item Tìm giá trị lớn nhất của tổng $x + y$ và giá trị nhỏ nhất của hiệu $y - x$.\n'
        '\\end{enumEX}'
    ) % (sk1, sk2)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $x$ có hai chữ số phần thập phân làm tròn đến hàng phần mười được $%s$ nên $%s \\le x \\le %s$.\\\\\n'
        'Tương tự, $y$ có hai chữ số phần thập phân làm tròn đến hàng phần mười được $%s$ nên $%s \\le y \\le %s$.\n'
        '\\item Tính các giá trị cực trị:\\\\\n'
        '- Tổng $x + y$ đạt giá trị lớn nhất khi cả $x$ và $y$ đều lớn nhất: $%s + %s = %s$.\\\\\n'
        '- Hiệu $y - x$ đạt giá trị nhỏ nhất khi $y$ nhỏ nhất và $x$ lớn nhất: $%s - %s = %s$.\n'
        '\\end{enumEX}'
    ) % (
        sk1, _fmt_dec_fixed(xmin, 2), _fmt_dec_fixed(xmax, 2),
        sk2, _fmt_dec_fixed(ymin, 2), _fmt_dec_fixed(ymax, 2),
        _fmt_dec_fixed(xmax, 2), _fmt_dec_fixed(ymax, 2), _fmt_dec_fixed(max_sum, 2),
        _fmt_dec_fixed(ymin, 2), _fmt_dec_fixed(xmax, 2), _fmt_dec_fixed(min_diff, 2)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
