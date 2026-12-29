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


def _fmt_dec(val):
    if isinstance(val, Fraction):
        d = Decimal(val.numerator) / Decimal(val.denominator)
    elif isinstance(val, Decimal):
        d = val
    else:
        d = Decimal(str(val))
    s = format(d, 'f')
    if '.' in s:
        ip, fp = s.split('.')
        fp = fp.rstrip('0')
        s = ip + '.' + fp if fp else ip
    if s == '-0':
        s = '0'
    neg = s.startswith('-')
    body = s[1:] if neg else s
    if '.' in body:
        ip, fp = body.split('.')
        return ('-' if neg else '') + _fmt_int_sep(int(ip)) + ',' + fp
    return ('-' if neg else '') + _fmt_int_sep(int(body))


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
    neg = d < 0
    r = abs(d).quantize(q, rounding=ROUND_HALF_UP)
    if r == 0:
        return Decimal('0')
    return -r if neg else r


def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return _fmt_dec(Decimal(f.numerator))
    if f.numerator < 0:
        return '-\\dfrac{%d}{%d}' % (-f.numerator, f.denominator)
    return '\\dfrac{%d}{%d}' % (f.numerator, f.denominator)


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang2_p4_b4_c7_ds6(self):
    # Dạng 2: Phát hiện, giải thích và sửa lỗi sai về quy đổi đơn vị và Bài toán 2
    g_val = random.choice([250, 400, 600, 750])
    kg_val = random.choice([2, 4, 5])
    bad1 = Decimal(g_val * 100) / Decimal(kg_val)
    ok1 = Decimal(g_val * 100) / Decimal(kg_val * 1000)

    m = random.choice([20, 25, 40])
    ans2 = random.choice([80, 120, 160, 200])
    b_val = (ans2 * m) // 100
    bad2 = Decimal(b_val * m) / Decimal(100)

    noidungcauhoi = (
        'Trong bài kiểm tra, bạn Nam làm hai bài toán như sau:\\\\\n'
        '(1) Tính tỉ số phần trăm của $%d\\text{ g}$ và $%d\\text{ kg}$: $\\dfrac{%d}{%d} \\cdot 100\\%% = %s\\%%$.\\\\\n'
        '(2) Tìm một số biết $%d\\%%$ của nó bằng $%d$: $%d \\cdot \\dfrac{%d}{100} = %s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy chỉ ra chỗ sai trong mỗi bài làm của bạn Nam.\n'
        '\\item Trình bày lại lời giải đúng cho cả hai bài toán trên.\n'
        '\\end{enumEX}'
    ) % (g_val, kg_val, g_val, kg_val, _fmt_dec(bad1), m, b_val, b_val, m, _fmt_dec(bad2))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chỉ ra lỗi sai:\\\\\n'
        '- Ở câu (1): Khi tính tỉ số phần trăm của hai đại lượng, bắt buộc phải quy chúng về cùng một đơn vị đo. Bạn Nam đã chia trực tiếp $%d\\text{ g}$ cho $%d\\text{ kg}$ mà chưa đổi đơn vị.\\\\\n'
        '- Ở câu (2): Đây là bài toán tìm một số khi biết giá trị phần trăm của số đó, nên phải thực hiện phép chia cho $\\dfrac{%d}{100}$; bạn Nam lại thực hiện phép nhân nên sai.\n'
        '\\item Lời giải đúng:\\\\\n'
        '- Câu (1): Đổi $%d\\text{ kg} = %s\\text{ g}$. Tỉ số phần trăm của $%d\\text{ g}$ và $%d\\text{ kg}$ là $\\dfrac{%d}{%s} \\cdot 100\\%% = %s\\%%$.\\\\\n'
        '- Câu (2): Số cần tìm là $%d : \\dfrac{%d}{100} = %d \\cdot \\dfrac{100}{%d} = %d$.\n'
        '\\end{enumEX}'
    ) % (
        g_val, kg_val, m,
        kg_val, _fmt_int_sep(kg_val * 1000), g_val, kg_val, g_val, _fmt_int_sep(kg_val * 1000), _fmt_dec(ok1),
        b_val, m, b_val, m, ans2
    )
    return _p4_wrap(noidungcauhoi, loigiai)
