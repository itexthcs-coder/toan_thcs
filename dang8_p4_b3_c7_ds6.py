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

def bt_dang8_p4_b3_c7_ds6(self):
    # Dạng 8: Tự luận ước lượng biểu thức để xác định kết quả đúng trong 4 phương án và giải thích loại trừ (Bài 7.13 B30)
    a = Decimal('%d.%d' % (randint(220, 380), randint(1, 9)))
    b = Decimal('%d.%d%d' % (randint(620, 890), randint(1, 9), randint(1, 9)))
    c = Decimal('%d.%d' % (randint(42, 88), randint(1, 9)))
    exact = a + b + c

    # Construct 3 clearly wrong distractors (wrong order of magnitude or off by hundreds/tens)
    d_true = exact
    d_w1 = exact + Decimal('1000')
    d_w2 = exact - Decimal('600')
    d_w3 = exact + Decimal('1.20') if abs((exact * 100) % 100) > 10 else exact + Decimal('200')
    if d_w3 == exact + Decimal('1.20'):
        # Make d_w3 off by at least 200 so rounding estimation eliminates all 3!
        d_w3 = exact + Decimal('350')
    cands = [d_true, d_w1, d_w2, d_w3]
    random.shuffle(cands)

    ra = _round_dec(a, '1E+2')
    rb = _round_dec(b, '1E+2')
    rc = _round_dec(c, '1E+1')
    est = ra + rb + rc

    sa, sb, sc = _fmt_dec_fixed(a, 1), _fmt_dec_fixed(b, 2), _fmt_dec_fixed(c, 1)
    s_cands = '; '.join('$%s$' % _fmt_dec_fixed(v, 2) for v in cands)
    noidungcauhoi = (
        'Cho bốn số %s, biết rằng chỉ có đúng một số là kết quả của phép tính $S = %s + %s + %s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy ước lượng giá trị của $S$ bằng cách làm tròn hai số hạng đầu đến hàng trăm và số hạng thứ ba đến hàng chục.\n'
        '\\item Bằng cách ước lượng ở câu a) và tính toán kiểm chứng, hãy chỉ ra số nào là kết quả đúng của $S$ và giải thích vì sao ba số còn lại sai.\n'
        '\\end{enumEX}'
    ) % (s_cands, sa, sb, sc)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Làm tròn hai số hạng đầu đến hàng trăm và số hạng thứ ba đến hàng chục:\\\\\n'
        '$%s \\approx %s$;\\quad $%s \\approx %s$;\\quad $%s \\approx %s$.\\\\\n'
        'Giá trị ước lượng của $S$ là: $%s + %s + %s = %s$.\n'
        '\\item So với giá trị ước lượng $%s$, các số $%s$, $%s$, $%s$ đều chênh lệch vài trăm đơn vị nên chắc chắn không phải là kết quả đúng.\\\\\n'
        'Do đó kết quả đúng của phép tính là $%s$. Kiểm tra lại: $%s + %s + %s = %s$.\n'
        '\\end{enumEX}'
    ) % (
        sa, _fmt_dec_fixed(ra, 0), sb, _fmt_dec_fixed(rb, 0), sc, _fmt_dec_fixed(rc, 0),
        _fmt_dec_fixed(ra, 0), _fmt_dec_fixed(rb, 0), _fmt_dec_fixed(rc, 0), _fmt_dec_fixed(est, 0),
        _fmt_dec_fixed(est, 0),
        _fmt_dec_fixed(d_w1, 2), _fmt_dec_fixed(d_w2, 2), _fmt_dec_fixed(d_w3, 2),
        _fmt_dec_fixed(d_true, 2), sa, sb, sc, _fmt_dec_fixed(d_true, 2)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
