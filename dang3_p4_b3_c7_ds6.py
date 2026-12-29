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

def bt_dang3_p4_b3_c7_ds6(self):
    # Dạng 3: Xác định hàng làm tròn từ 4 cặp số trước - sau và tính độ chênh lệch
    x1 = Decimal('%d.%d%d%d' % (randint(12, 45), randint(1, 8), randint(1, 4), randint(6, 9)))
    y1 = _round_dec(x1, '0.01')

    x2 = -Decimal('%d.%d%d%d' % (randint(21, 59), randint(6, 9), randint(1, 8), randint(1, 9)))
    y2 = _round_dec(x2, '1')

    x3 = Decimal('%d%d%d.%d' % (randint(1, 5), randint(1, 8), randint(6, 9), randint(1, 8)))
    y3 = _round_dec(x3, '1E+1')

    x4 = Decimal('%d.%d' % (randint(12500, 38500), randint(1, 9)))
    # ensure hundreds digit is non-5 or safe
    y4 = _round_dec(x4, '1E+3')

    d1 = abs(x1 - y1)
    d2 = abs(x2 - y2)

    noidungcauhoi = (
        'Cho bốn số ban đầu và kết quả sau khi làm tròn tương ứng như sau:\\\\\n'
        '$x_1 = %s \\rightarrow y_1 = %s$;\\quad $x_2 = %s \\rightarrow y_2 = %s$;\\quad '
        '$x_3 = %s \\rightarrow y_3 = %s$;\\quad $x_4 = %s \\rightarrow y_4 = %s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy cho biết mỗi số $x_1, x_2, x_3, x_4$ đã được làm tròn đến hàng nào và giải thích.\n'
        '\\item Tính tổng độ lệch $|x_1 - y_1| + |x_2 - y_2|$.\n'
        '\\end{enumEX}'
    ) % (
        _fmt_dec_fixed(x1, 3), _fmt_dec_fixed(y1, 2),
        _fmt_dec_fixed(x2, 3), _fmt_dec_fixed(y2, 0),
        _fmt_dec_fixed(x3, 1), _fmt_dec_fixed(y3, 0),
        _fmt_dec_fixed(x4, 1), _fmt_dec_fixed(y4, 0)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xác định hàng làm tròn:\\\\\n'
        '- $x_1 = %s$ làm tròn thành $y_1 = %s$: số kết quả có hai chữ số ở phần thập phân và chữ số hàng phần nghìn của $x_1$ là $%s \\ge 5$ (làm tăng chữ số hàng phần trăm lên $1$) nên $x_1$ được làm tròn đến \\textbf{hàng phần trăm}.\\\\\n'
        '- $x_2 = %s$ làm tròn thành $y_2 = %s$: kết quả là số nguyên và xét số đối $%s$ có chữ số hàng phần mười là $%s \\ge 5$ nên $x_2$ được làm tròn đến \\textbf{hàng đơn vị}.\\\\\n'
        '- $x_3 = %s$ làm tròn thành $y_3 = %s$: chữ số hàng đơn vị là $%s \\ge 5$ và được thay bằng chữ số $0$ ở hàng đơn vị nên $x_3$ được làm tròn đến \\textbf{hàng chục}.\\\\\n'
        '- $x_4 = %s$ làm tròn thành $y_4 = %s$: ba chữ số cuối phần nguyên được thay bằng $000$ nên $x_4$ được làm tròn đến \\textbf{hàng nghìn}.\n'
        '\\item Độ lệch của hai cặp đầu tiên là:\\\\\n'
        '$|x_1 - y_1| = |%s - %s| = %s$;\\quad $|x_2 - y_2| = |%s - (%s)| = %s$.\\\\\n'
        'Tổng độ lệch bằng $%s + %s = %s$.\n'
        '\\end{enumEX}'
    ) % (
        _fmt_dec_fixed(x1, 3), _fmt_dec_fixed(y1, 2), str(x1).split('.')[1][2],
        _fmt_dec_fixed(x2, 3), _fmt_dec_fixed(y2, 0), _fmt_dec_fixed(-x2, 3), str(-x2).split('.')[1][0],
        _fmt_dec_fixed(x3, 1), _fmt_dec_fixed(y3, 0), str(int(x3))[-1],
        _fmt_dec_fixed(x4, 1), _fmt_dec_fixed(y4, 0),
        _fmt_dec_fixed(x1, 3), _fmt_dec_fixed(y1, 2), _fmt_dec_exact(d1),
        _fmt_dec_fixed(x2, 3), _fmt_dec_fixed(y2, 0), _fmt_dec_exact(d2),
        _fmt_dec_exact(d1), _fmt_dec_exact(d2), _fmt_dec_exact(d1 + d2)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
