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

def bt_dang5_p4_b3_c7_ds6(self):
    # Dạng 5: Chia số thập phân âm dương, làm tròn thương ở nhiều hàng và tính tổng
    while True:
        p = random.choice([Decimal('0.3'), Decimal('0.6'), Decimal('0.7'), Decimal('0.9')])
        m = -Decimal('%d.%d' % (randint(5, 14), randint(1, 9)))
        q = random.choice([Decimal('0.7'), Decimal('1.1'), Decimal('1.3')])
        n = Decimal('%d.%d' % (randint(8, 22), randint(1, 9)))
        if (abs(m * 10) % (p * 10)) != 0 and (n * 10) % (q * 10) != 0:
            break

    A = m / p
    B = n / (-q)
    rA_1, rA_2 = _round_dec(A, '0.1'), _round_dec(A, '0.01')
    rB_1, rB_2 = _round_dec(B, '0.1'), _round_dec(B, '0.01')

    sm, sp_, sn, sq = _fmt_dec_fixed(m, 1), _fmt_dec_fixed(p, 1), _fmt_dec_fixed(n, 1), _fmt_dec_fixed(q, 1)
    noidungcauhoi = (
        'Cho hai thương $A = (%s) : %s$ và $B = %s : (-%s)$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Thực hiện hai phép chia và viết giá trị của $A, B$ đến $4$ chữ số ở phần thập phân.\n'
        '\\item Làm tròn $A$ và $B$ đến hàng phần mười, hàng phần trăm rồi tính tổng hai kết quả sau khi làm tròn đến hàng phần trăm.\n'
        '\\end{enumEX}'
    ) % (sm, sp_, sn, sq)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Ta có:\\\\\n'
        '$A = (%s) : %s = -(%s : %s) = %s\\ldots$;\\\\\n'
        '$B = %s : (-%s) = -(%s : %s) = %s\\ldots$\n'
        '\\item Làm tròn đến hàng phần mười và hàng phần trăm:\\\\\n'
        '- Với $A \\approx %s$: làm tròn đến hàng phần mười được $%s$, đến hàng phần trăm được $%s$.\\\\\n'
        '- Với $B \\approx %s$: làm tròn đến hàng phần mười được $%s$, đến hàng phần trăm được $%s$.\\\\\n'
        'Tổng hai kết quả làm tròn đến hàng phần trăm là: $(%s) + (%s) = %s$.\n'
        '\\end{enumEX}'
    ) % (
        sm, sp_, _fmt_dec_fixed(-m, 1), sp_, _fmt_dec_fixed(A, 4),
        sn, sq, sn, sq, _fmt_dec_fixed(B, 4),
        _fmt_dec_fixed(A, 4), _fmt_dec_fixed(rA_1, 1), _fmt_dec_fixed(rA_2, 2),
        _fmt_dec_fixed(B, 4), _fmt_dec_fixed(rB_1, 1), _fmt_dec_fixed(rB_2, 2),
        _fmt_dec_fixed(rA_2, 2), _fmt_dec_fixed(rB_2, 2), _fmt_dec_fixed(rA_2 + rB_2, 2)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
