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

def bt_dang13_p4_b3_c7_ds6(self):
    # Dạng 13: Chứng minh hai biểu thức cho kết quả làm tròn giống nhau và tìm các số nguyên nằm giữa
    while True:
        x_v = -Decimal('%d.%d' % (randint(2, 5), randint(1, 9)))
        y_v = Decimal('%d.%d' % (randint(1, 3), randint(1, 9)))
        z_v = Decimal('%d.%d' % (randint(2, 4), randint(1, 9)))
        A = x_v + y_v * z_v

        u_v = Decimal('%d.%d' % (randint(12, 24), randint(2, 8)))
        v_v = Decimal('%d.%d' % (randint(2, 4), randint(1, 4)))
        w_v = Decimal('%d.%d' % (randint(1, 3), randint(1, 9)))
        B = u_v / v_v - w_v

        if A != B and abs(A - B) > Decimal('0.05'):
            rA = _round_dec(A, '1')
            rB = _round_dec(B, '1')
            if rA == rB and Decimal('0.5') <= A <= Decimal('8.5'):
                break

    low, high = min(A, B), max(A, B)
    ints_between = [k for k in range(-10, 20) if low < Decimal(k) < high]
    if ints_between:
        s_ints = ', '.join(str(k) for k in ints_between)
        int_msg = 'Các số nguyên nằm giữa $A$ và $B$ là: $%s$.' % s_ints
    else:
        int_msg = 'Không có số nguyên nào nằm giữa $A$ và $B$ (vì cả $A$ và $B$ đều nằm giữa hai số nguyên liên tiếp $%d$ và $%d$).' % (int(math.floor(float(low))), int(math.floor(float(low))) + 1)

    sx, sy, sz = _fmt_dec_fixed(x_v, 1), _fmt_dec_fixed(y_v, 1), _fmt_dec_fixed(z_v, 1)
    su, sv, sw = _fmt_dec_fixed(u_v, 1), _fmt_dec_fixed(v_v, 1), _fmt_dec_fixed(w_v, 1)
    noidungcauhoi = (
        'Cho hai biểu thức $A = (%s) + %s \\cdot %s$ và $B = %s : %s - %s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính giá trị của $A$ và $B$ (nếu chia không hết thì viết đến $4$ chữ số thập phân) rồi chứng tỏ kết quả làm tròn của $A$ và $B$ đến hàng đơn vị bằng nhau.\n'
        '\\item Tìm tất cả các số nguyên nằm giữa $A$ và $B$ (tức là thỏa mãn $\\min(A, B) < n < \\max(A, B)$).\n'
        '\\end{enumEX}'
    ) % (sx, sy, sz, su, sv, sw)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Ta có:\\\\\n'
        '$A = (%s) + %s = %s$, làm tròn đến hàng đơn vị được $%s$.\\\\\n'
        '$B = %s - %s = %s$, làm tròn đến hàng đơn vị được $%s$.\\\\\n'
        'Vậy kết quả làm tròn đến hàng đơn vị của $A$ và $B$ bằng nhau và cùng bằng $%s$.\n'
        '\\item Vì $%s < %s$, đối chiếu các số nguyên quanh khoảng này ta có: %s\n'
        '\\end{enumEX}'
    ) % (
        sx, _fmt_dec_exact(y_v * z_v), _fmt_dec_exact(A), _fmt_dec_fixed(rA, 0),
        _fmt_dec_fixed(u_v / v_v, 4), sw, _fmt_dec_fixed(B, 4), _fmt_dec_fixed(rB, 0),
        _fmt_dec_fixed(rA, 0),
        _fmt_dec_fixed(low, 4), _fmt_dec_fixed(high, 4), int_msg
    )
    return _p4_wrap(noidungcauhoi, loigiai)
