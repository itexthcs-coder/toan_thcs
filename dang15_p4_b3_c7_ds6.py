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

def bt_dang15_p4_b3_c7_ds6(self):
    # Dạng 15: Biểu diễn 3 điểm trên trục số, làm tròn tọa độ và so sánh độ dài đoạn thẳng (TikZ cố định tọa độ)
    a_v = -Decimal('%d.%d%d' % (randint(2, 4), randint(1, 8), randint(1, 9)))
    b_v = -Decimal('%d.%d%d' % (randint(0, 1), randint(2, 8), randint(1, 9)))
    c_v = Decimal('%d.%d%d' % (randint(2, 5), randint(1, 8), randint(1, 9)))

    ra0, rb0, rc0 = _round_dec(a_v, '1'), _round_dec(b_v, '1'), _round_dec(c_v, '1')
    ra1, rb1, rc1 = _round_dec(a_v, '0.1'), _round_dec(b_v, '0.1'), _round_dec(c_v, '0.1')
    ac_exact = c_v - a_v
    ac_r1 = _round_dec(ac_exact, '0.1')
    ac_est = rc0 - ra0

    sa, sb, sc = _fmt_dec_fixed(a_v, 2), _fmt_dec_fixed(b_v, 2), _fmt_dec_fixed(c_v, 2)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (-4.5,0) -- (4.8,0);\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (-3.2,0);\n'
        '\\coordinate (B) at (-1.3,0);\n'
        '\\coordinate (C) at (3.4,0);\n'
        '\\fill (O) circle (1.2pt) node[below=4pt] {$0$};\n'
        '\\fill (A) circle (1.5pt) node[above=4pt] {$A$} node[below=4pt] {$%s$};\n'
        '\\fill (B) circle (1.5pt) node[above=4pt] {$B$} node[below=4pt] {$%s$};\n'
        '\\fill (C) circle (1.5pt) node[above=4pt] {$C$} node[below=4pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (sa, sb, sc)

    noidungcauhoi = (
        'Trên trục số cho ba điểm $A, B, C$ lần lượt biểu diễn các số $%s$; $%s$; $%s$ như hình vẽ:\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Làm tròn các số biểu diễn ba điểm $A, B, C$ đến hàng đơn vị và đến hàng phần mười.\n'
        '\\item Tính độ dài đoạn thẳng $AC$ chính xác rồi làm tròn đến hàng phần mười; so sánh với ước lượng độ dài $AC$ tính theo các số đã làm tròn đến hàng đơn vị ở câu a).\n'
        '\\end{enumEX}'
    ) % (sa, sb, sc, tikz)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Kết quả làm tròn:\\\\\n'
        '- Đến hàng đơn vị: $A \\approx %s$; $B \\approx %s$; $C \\approx %s$.\\\\\n'
        '- Đến hàng phần mười: $A \\approx %s$; $B \\approx %s$; $C \\approx %s$.\n'
        '\\item Độ dài chính xác đoạn $AC = %s - (%s) = %s$, làm tròn đến hàng phần mười được $%s$.\\\\\n'
        'Nếu tính theo các số làm tròn đến hàng đơn vị thì ước lượng $AC \\approx %s - (%s) = %s$.\\\\\n'
        'Độ lệch giữa hai giá trị là $|%s - %s| = %s$.\n'
        '\\end{enumEX}'
    ) % (
        _fmt_dec_fixed(ra0, 0), _fmt_dec_fixed(rb0, 0), _fmt_dec_fixed(rc0, 0),
        _fmt_dec_fixed(ra1, 1), _fmt_dec_fixed(rb1, 1), _fmt_dec_fixed(rc1, 1),
        sc, sa, _fmt_dec_fixed(ac_exact, 2), _fmt_dec_fixed(ac_r1, 1),
        _fmt_dec_fixed(rc0, 0), _fmt_dec_fixed(ra0, 0), _fmt_dec_fixed(ac_est, 0),
        _fmt_dec_fixed(ac_r1, 1), _fmt_dec_fixed(ac_est, 0), _fmt_dec_exact(abs(ac_r1 - ac_est))
    )
    return _p4_wrap(noidungcauhoi, loigiai)
