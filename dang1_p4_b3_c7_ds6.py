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

def bt_dang1_p4_b3_c7_ds6(self):
    # Dạng 1: Làm tròn số thập phân dương và số thập phân âm đến nhiều hàng, lập bảng tổng hợp
    a = Decimal('%d.%d%d%d%d' % (randint(12, 78), randint(1, 8), random.choice([2, 3, 5, 7, 8]), randint(1, 9), randint(1, 9)))
    b = -Decimal('%d.%d%d%d%d' % (randint(15, 69), random.choice([1, 4, 5, 6, 8]), randint(1, 9), random.choice([2, 5, 6, 8]), randint(1, 9)))

    a_u, a_1, a_2 = _round_dec(a, '1'), _round_dec(a, '0.1'), _round_dec(a, '0.01')
    b_u, b_1, b_2 = _round_dec(b, '1'), _round_dec(b, '0.1'), _round_dec(b, '0.01')

    sa, sb = _fmt_dec_fixed(a, 4), _fmt_dec_fixed(b, 4)
    noidungcauhoi = (
        'Cho hai số thập phân $a = %s$ và $b = %s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trình bày chi tiết cách làm tròn mỗi số $a$ và $b$ đến hàng đơn vị, hàng phần mười và hàng phần trăm.\n'
        '\\item Lập bảng tổng hợp các kết quả làm tròn thu được ở câu a).\n'
        '\\end{enumEX}'
    ) % (sa, sb)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Làm tròn số thập phân dương $a = %s$:\\\\\n'
        '- Đến hàng đơn vị: chữ số hàng phần mười là $%s$ nên làm tròn được $%s$.\\\\\n'
        '- Đến hàng phần mười: chữ số hàng phần trăm là $%s$ nên làm tròn được $%s$.\\\\\n'
        '- Đến hàng phần trăm: chữ số hàng phần nghìn là $%s$ nên làm tròn được $%s$.\\\\\n'
        'Làm tròn số thập phân âm $b = %s$ (làm tròn số đối $%s$ rồi đặt dấu "$-$" trước kết quả):\\\\\n'
        '- Đến hàng đơn vị: $%s \\approx %s \\Rightarrow b \\approx %s$.\\\\\n'
        '- Đến hàng phần mười: $%s \\approx %s \\Rightarrow b \\approx %s$.\\\\\n'
        '- Đến hàng phần trăm: $%s \\approx %s \\Rightarrow b \\approx %s$.\n'
        '\\item Bảng tổng hợp kết quả làm tròn:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|c|}\n'
        '\\hline\n'
        'Số ban đầu & Hàng đơn vị & Hàng phần mười & Hàng phần trăm \\\\\n'
        '\\hline\n'
        '$%s$ & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '$%s$ & $%s$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\end{enumEX}'
    ) % (
        sa, str(a).split('.')[1][0], _fmt_dec_fixed(a_u, 0),
        str(a).split('.')[1][1], _fmt_dec_fixed(a_1, 1),
        str(a).split('.')[1][2], _fmt_dec_fixed(a_2, 2),
        sb, _fmt_dec_fixed(-b, 4),
        _fmt_dec_fixed(-b, 4), _fmt_dec_fixed(-b_u, 0), _fmt_dec_fixed(b_u, 0),
        _fmt_dec_fixed(-b, 4), _fmt_dec_fixed(-b_1, 1), _fmt_dec_fixed(b_1, 1),
        _fmt_dec_fixed(-b, 4), _fmt_dec_fixed(-b_2, 2), _fmt_dec_fixed(b_2, 2),
        sa, _fmt_dec_fixed(a_u, 0), _fmt_dec_fixed(a_1, 1), _fmt_dec_fixed(a_2, 2),
        sb, _fmt_dec_fixed(b_u, 0), _fmt_dec_fixed(b_1, 1), _fmt_dec_fixed(b_2, 2)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
