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

def bt_dang16_p4_b4_c7_ds6(self):
    # Dạng 16 (Thực tế): Thành phần dinh dưỡng trong gạo tẻ và khối lượng các chất (Bài 7.23 B31)
    carb = Decimal(random.choice(['74.5', '75.0', '76.2']))
    prot = Decimal(random.choice(['7.8', '8.1', '8.4']))
    fat = Decimal(random.choice(['1.2', '1.3', '1.5']))
    other = Decimal(100) - carb - prot - fat
    kg_rice = Decimal(random.choice(['1.5', '2.0', '2.5']))
    g_rice = kg_rice * Decimal(1000)
    prot_g = (g_rice / Decimal(100)) * prot
    fat_g = (g_rice / Decimal(100)) * fat

    noidungcauhoi = (
        'Theo bảng dinh dưỡng, trong $100\\text{ g}$ gạo tẻ có chứa khoảng $%s\\text{ g}$ chất bột đường, $%s\\text{ g}$ chất đạm, $%s\\text{ g}$ chất béo và phần còn lại là nước cùng các vi chất khác.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính tỉ lệ phần trăm khối lượng của chất bột đường, chất đạm, chất béo và phần nước cùng vi chất khác có trong $100\\text{ g}$ gạo tẻ đó.\n'
        '\\item Trong $%s\\text{ kg}$ gạo tẻ loại này có chứa bao nhiêu gam chất đạm và bao nhiêu gam chất béo?\n'
        '\\end{enumEX}'
    ) % (_fmt_dec(carb), _fmt_dec(prot), _fmt_dec(fat), _fmt_dec(kg_rice))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong $100\\text{ g}$ gạo tẻ, tỉ lệ phần trăm khối lượng từng thành phần là:\\\\\n'
        '- Chất bột đường: $\\dfrac{%s}{100} \\cdot 100\\%% = %s\\%%$; chất đạm: $%s\\%%$; chất béo: $%s\\%%$.\\\\\n'
        '- Nước và các vi chất khác chiếm: $100\\%% - (%s\\%% + %s\\%% + %s\\%%) = %s\\%%$.\n'
        '\\item Đổi $%s\\text{ kg} = %s\\text{ g}$.\\\\\n'
        'Khối lượng chất đạm trong $%s\\text{ kg}$ gạo là: $%s \\cdot \\dfrac{%s}{100} = %s\\text{ (g)}$.\\\\\n'
        'Khối lượng chất béo trong $%s\\text{ kg}$ gạo là: $%s \\cdot \\dfrac{%s}{100} = %s\\text{ (g)}$.\n'
        '\\end{enumEX}'
    ) % (
        _fmt_dec(carb), _fmt_dec(carb), _fmt_dec(prot), _fmt_dec(fat),
        _fmt_dec(carb), _fmt_dec(prot), _fmt_dec(fat), _fmt_dec(other),
        _fmt_dec(kg_rice), _fmt_dec(g_rice),
        _fmt_dec(kg_rice), _fmt_dec(g_rice), _fmt_dec(prot), _fmt_dec(prot_g),
        _fmt_dec(kg_rice), _fmt_dec(g_rice), _fmt_dec(fat), _fmt_dec(fat_g)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
