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

def bt_dang4_p4_b3_c7_ds6(self):
    # Dạng 4: Tính biểu thức theo 2 cách (ước lượng trước khi tính và tính đúng rồi làm tròn sau)
    x_v = Decimal('%d.%d%d' % (randint(12, 24), randint(1, 4), randint(2, 8)))
    y_v = Decimal('%d.%d' % (randint(3, 7), randint(6, 9)))
    z_v = Decimal('%d.%d%d' % (randint(14, 35), randint(6, 9), randint(1, 8)))

    rx, ry, rz = _round_dec(x_v, '1'), _round_dec(y_v, '1'), _round_dec(z_v, '1')
    est_val = rx * ry + rz
    exact_val = x_v * y_v + z_v
    exact_r1 = _round_dec(exact_val, '0.1')
    diff_1 = abs(exact_r1 - est_val)

    sx, sy, sz = _fmt_dec_fixed(x_v, 2), _fmt_dec_fixed(y_v, 1), _fmt_dec_fixed(z_v, 2)
    noidungcauhoi = (
        'Cho biểu thức $A = %s \\cdot %s + %s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy ước lượng giá trị của $A$ bằng cách làm tròn các số trong biểu thức đến hàng đơn vị trước khi thực hiện phép tính.\n'
        '\\item Tính giá trị chính xác của $A$, làm tròn kết quả tìm được đến hàng phần mười rồi tính độ chênh lệch giữa hai kết quả ở câu a) và câu b).\n'
        '\\end{enumEX}'
    ) % (sx, sy, sz)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Làm tròn các số đến hàng đơn vị:\\\\\n'
        '$%s \\approx %s$;\\quad $%s \\approx %s$;\\quad $%s \\approx %s$.\\\\\n'
        'Giá trị ước lượng của $A$ là: $%s \\cdot %s + %s = %s + %s = %s$.\n'
        '\\item Tính chính xác biểu thức $A$:\\\\\n'
        '$A = %s \\cdot %s + %s = %s + %s = %s$.\\\\\n'
        'Làm tròn giá trị chính xác của $A$ đến hàng phần mười ta được $%s$.\\\\\n'
        'Độ chênh lệch giữa hai kết quả là $|%s - %s| = %s$.\n'
        '\\end{enumEX}'
    ) % (
        sx, _fmt_dec_fixed(rx, 0), sy, _fmt_dec_fixed(ry, 0), sz, _fmt_dec_fixed(rz, 0),
        _fmt_dec_fixed(rx, 0), _fmt_dec_fixed(ry, 0), _fmt_dec_fixed(rz, 0),
        _fmt_int_sep(int(rx * ry)), _fmt_dec_fixed(rz, 0), _fmt_dec_fixed(est_val, 0),
        sx, sy, sz, _fmt_dec_exact(x_v * y_v), sz, _fmt_dec_exact(exact_val),
        _fmt_dec_fixed(exact_r1, 1),
        _fmt_dec_fixed(exact_r1, 1), _fmt_dec_fixed(est_val, 0), _fmt_dec_exact(diff_1)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
