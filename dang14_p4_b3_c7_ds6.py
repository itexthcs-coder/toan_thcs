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

def bt_dang14_p4_b3_c7_ds6(self):
    # Dạng 14: So sánh ước lượng thiếu và ước lượng dư cho tích hai số thập phân
    x1 = Decimal('%d.%d' % (randint(5, 12), randint(1, 4)))
    y1 = Decimal('%d.%d' % (randint(3, 9), randint(1, 4)))
    rx1, ry1 = _round_dec(x1, '1'), _round_dec(y1, '1')
    p1_est, p1_ex = rx1 * ry1, x1 * y1

    x2 = Decimal('%d.%d' % (randint(5, 12), randint(6, 9)))
    y2 = Decimal('%d.%d' % (randint(3, 9), randint(6, 9)))
    rx2, ry2 = _round_dec(x2, '1'), _round_dec(y2, '1')
    p2_est, p2_ex = rx2 * ry2, x2 * y2

    noidungcauhoi = (
        'Cho hai tích $P = %s \\cdot %s$ và $Q = %s \\cdot %s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy ước lượng giá trị của $P$ và $Q$ bằng cách làm tròn các thừa số đến hàng đơn vị.\n'
        '\\item Tính giá trị chính xác của $P, Q$ rồi so sánh với kết quả ước lượng tương ứng; từ đó rút ra nhận xét khi nào phép ước lượng tích cho giá trị nhỏ hơn (hoặc lớn hơn) giá trị thật.\n'
        '\\end{enumEX}'
    ) % (_fmt_dec_fixed(x1, 1), _fmt_dec_fixed(y1, 1), _fmt_dec_fixed(x2, 1), _fmt_dec_fixed(y2, 1))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Làm tròn các thừa số đến hàng đơn vị:\\\\\n'
        '- Với $P$: $%s \\approx %s$ và $%s \\approx %s$, nên ước lượng $P \\approx %s \\cdot %s = %s$.\\\\\n'
        '- Với $Q$: $%s \\approx %s$ và $%s \\approx %s$, nên ước lượng $Q \\approx %s \\cdot %s = %s$.\n'
        '\\item Tính giá trị chính xác:\\\\\n'
        '- $P = %s \\cdot %s = %s > %s$ (ước lượng $%s$ nhỏ hơn giá trị thật).\\\\\n'
        '- $Q = %s \\cdot %s = %s < %s$ (ước lượng $%s$ lớn hơn giá trị thật).\\\\\n'
        'Nhận xét: Khi cả hai thừa số đều được làm tròn xuống thì kết quả ước lượng nhỏ hơn giá trị thật; khi cả hai thừa số đều được làm tròn lên thì kết quả ước lượng lớn hơn giá trị thật.\n'
        '\\end{enumEX}'
    ) % (
        _fmt_dec_fixed(x1, 1), _fmt_dec_fixed(rx1, 0), _fmt_dec_fixed(y1, 1), _fmt_dec_fixed(ry1, 0),
        _fmt_dec_fixed(rx1, 0), _fmt_dec_fixed(ry1, 0), _fmt_dec_fixed(p1_est, 0),
        _fmt_dec_fixed(x2, 1), _fmt_dec_fixed(rx2, 0), _fmt_dec_fixed(y2, 1), _fmt_dec_fixed(ry2, 0),
        _fmt_dec_fixed(rx2, 0), _fmt_dec_fixed(ry2, 0), _fmt_dec_fixed(p2_est, 0),
        _fmt_dec_fixed(x1, 1), _fmt_dec_fixed(y1, 1), _fmt_dec_exact(p1_ex), _fmt_dec_fixed(p1_est, 0), _fmt_dec_fixed(p1_est, 0),
        _fmt_dec_fixed(x2, 1), _fmt_dec_fixed(y2, 1), _fmt_dec_exact(p2_ex), _fmt_dec_fixed(p2_est, 0), _fmt_dec_fixed(p2_est, 0)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
