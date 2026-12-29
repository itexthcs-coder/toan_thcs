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

def bt_dang7_p4_b3_c7_ds6(self):
    # Dạng 7: Tìm tập chữ số thay vào dấu * cho hai số thỏa mãn điều kiện làm tròn và lấy giao
    ip1 = randint(4, 18)
    d1 = randint(2, 7)
    d3 = randint(1, 9)
    up1 = random.choice([True, False])
    t1 = Decimal('%d.%d' % (ip1, d1 + 1)) if up1 else Decimal('%d.%d' % (ip1, d1))
    s1 = [5, 6, 7, 8, 9] if up1 else [0, 1, 2, 3, 4]

    ip2 = randint(12, 39)
    d2_2 = randint(1, 8)
    d2_3 = randint(1, 9)
    # Y = -ip2.*d2_2d2_3 rounded to unit
    up2 = random.choice([True, False])
    t2 = -(Decimal(ip2 + 1)) if up2 else -(Decimal(ip2))
    s2 = [5, 6, 7, 8, 9] if up2 else [0, 1, 2, 3, 4]

    inter = sorted(list(set(s1) & set(s2)))
    if not inter:
        # guarantee non-empty or handle cleanly! Let's explain either way, or force up1 == up2 or partially overlap? Wait: sets {0..4} and {5..9} are disjoint if up1 != up2!
        pass

    s1_txt = '; '.join(str(v) for v in s1)
    s2_txt = '; '.join(str(v) for v in s2)
    inter_txt = '; '.join(str(v) for v in inter) if inter else '\\text{không có chữ số nào (tập rỗng)}'

    noidungcauhoi = (
        'Cho hai số thập phân $X = %d,%d*%d$ và $Y = -%d,*%d%d$ (trong đó $*$ là một chữ số).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm tất cả các chữ số $*$ để khi làm tròn $X$ đến hàng phần mười ta được $%s$.\n'
        '\\item Tìm tất cả các chữ số $*$ để khi làm tròn $Y$ đến hàng đơn vị ta được $%s$. Có chữ số $*$ nào thỏa mãn đồng thời cả hai điều kiện trên không?\n'
        '\\end{enumEX}'
    ) % (ip1, d1, d3, ip2, d2_2, d2_3, _fmt_dec_fixed(t1, 1), _fmt_dec_fixed(t2, 0))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Để $X = %d,%d*%d$ làm tròn đến hàng phần mười được $%s$, chữ số hàng phần trăm $*$ phải thỏa mãn $%s$.\\\\\n'
        'Vậy các chữ số $*$ thỏa mãn câu a) là: $%s$.\n'
        '\\item Số đối của $Y$ là $|Y| = %d,*%d%d$. Để làm tròn $Y$ đến hàng đơn vị được $%s$, số đối $|Y|$ phải làm tròn đến hàng đơn vị được $%s$.\\\\\n'
        'Do đó chữ số hàng phần mười $*$ phải thỏa mãn $%s$, tức là $* \\in \\{%s\\}$.\\\\\n'
        'Đối chiếu hai tập hợp trên, các chữ số $*$ thỏa mãn đồng thời cả hai điều kiện là: $%s$.\n'
        '\\end{enumEX}'
    ) % (
        ip1, d1, d3, _fmt_dec_fixed(t1, 1), '* \\ge 5' if up1 else '* < 5', s1_txt,
        ip2, d2_2, d2_3, _fmt_dec_fixed(t2, 0), _fmt_dec_fixed(-t2, 0),
        '* \\ge 5' if up2 else '* < 5', s2_txt, inter_txt
    )
    return _p4_wrap(noidungcauhoi, loigiai)
