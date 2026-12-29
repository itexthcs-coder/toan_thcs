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

def bt_dang1_p4_b4_c7_ds6(self):
    # Dạng 1: Quy đổi đơn vị, tính tỉ số tối giản và tỉ số phần trăm của hai cặp đại lượng khác đơn vị
    cm_val = random.choice([45, 60, 75, 90, 120])
    m_val = random.choice([2, 3])
    f1 = Fraction(cm_val, m_val * 100)
    pct1 = _round_dec(Decimal(cm_val * 100) / Decimal(m_val * 100), '0.1')

    min_val = random.choice([18, 24, 36, 45, 54])
    hr_val = random.choice([2, 3])
    f2 = Fraction(min_val, hr_val * 60)
    pct2 = _round_dec(Decimal(min_val * 100) / Decimal(hr_val * 60), '0.1')
    while pct1 == pct2:
        min_val += 6
        f2 = Fraction(min_val, hr_val * 60)
        pct2 = _round_dec(Decimal(min_val * 100) / Decimal(hr_val * 60), '0.1')

    comp_txt = 'Cặp (1) có tỉ số phần trăm lớn hơn' if pct1 > pct2 else 'Cặp (2) có tỉ số phần trăm lớn hơn'

    noidungcauhoi = (
        'Cho hai cặp đại lượng sau: (1) $%d\\text{ cm}$ và $%d\\text{ m}$; (2) $%d$ phút và $%d$ giờ.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Quy đổi về cùng đơn vị đo để tính tỉ số tối giản của mỗi cặp đại lượng trên.\n'
        '\\item Tính tỉ số phần trăm của từng cặp đại lượng và cho biết cặp nào có tỉ số phần trăm lớn hơn.\n'
        '\\end{enumEX}'
    ) % (cm_val, m_val, min_val, hr_val)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Quy đổi đơn vị và lập tỉ số:\\\\\n'
        '- Cặp (1): Đổi $%d\\text{ m} = %d\\text{ cm}$. Tỉ số cần tìm là $\\dfrac{%d}{%d} = %s$.\\\\\n'
        '- Cặp (2): Đổi $%d$ giờ $= %d$ phút. Tỉ số cần tìm là $\\dfrac{%d}{%d} = %s$.\n'
        '\\item Tỉ số phần trăm của từng cặp:\\\\\n'
        '- Cặp (1): $\\dfrac{%d}{%d} \\cdot 100\\%% = %s\\%%$.\\\\\n'
        '- Cặp (2): $\\dfrac{%d}{%d} \\cdot 100\\%% = %s\\%%$.\\\\\n'
        'So sánh $%s\\%%$ và $%s\\%%$, ta kết luận: %s.\n'
        '\\end{enumEX}'
    ) % (
        m_val, m_val * 100, cm_val, m_val * 100, _fmt_frac(f1),
        hr_val, hr_val * 60, min_val, hr_val * 60, _fmt_frac(f2),
        cm_val, m_val * 100, _fmt_dec(pct1),
        min_val, hr_val * 60, _fmt_dec(pct2),
        _fmt_dec(pct1), _fmt_dec(pct2), comp_txt
    )
    return _p4_wrap(noidungcauhoi, loigiai)
