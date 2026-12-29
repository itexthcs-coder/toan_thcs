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

def bt_dang17_p4_b4_c7_ds6(self):
    # Dạng 17 (Thực tế): Tính tiền mua hàng siêu thị cộng thuế giá trị gia tăng VAT 10% (Bài 7.24 B31)
    w1 = Decimal(random.choice(['2.5', '3.5', '4.0']))
    p1 = Decimal(random.choice([18, 22, 24]))
    w2 = Decimal(random.choice(['3.0', '4.0', '4.5']))
    p2 = Decimal(random.choice(['15.6', '16.4', '18.2']))
    w3 = Decimal(random.choice(['1.5', '2.0']))
    p3 = Decimal(random.choice([32, 36, 42]))

    sub_tot = w1 * p1 + w2 * p2 + w3 * p3
    vat = (sub_tot * Decimal(10)) / Decimal(100)
    grand_tot = sub_tot + vat

    noidungcauhoi = (
        'Bạn Cường đi siêu thị mua $%s\\text{ kg}$ khoai tây giá $%s$ nghìn đồng/kg; $%s\\text{ kg}$ củ cải giá $%s$ nghìn đồng/kg và $%s\\text{ kg}$ cà chua giá $%s$ nghìn đồng/kg (giá chưa tính thuế).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính tổng số tiền hàng bạn Cường mua trước khi tính thuế.\n'
        '\\item Khi thanh toán, bạn Cường phải trả thêm thuế giá trị gia tăng VAT bằng $10\\%%$ tổng số tiền hàng. Tính số tiền thuế VAT và tổng số tiền bạn Cường phải thanh toán.\n'
        '\\end{enumEX}'
    ) % (_fmt_dec(w1), _fmt_dec(p1), _fmt_dec(w2), _fmt_dec(p2), _fmt_dec(w3), _fmt_dec(p3))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tổng số tiền hàng trước thuế là:\\\\\n'
        '$%s \\cdot %s + %s \\cdot %s + %s \\cdot %s = %s + %s + %s = %s$ (nghìn đồng).\n'
        '\\item Số tiền thuế VAT phải trả thêm là: $%s \\cdot \\dfrac{10}{100} = %s$ (nghìn đồng).\\\\\n'
        'Tổng số tiền bạn Cường phải thanh toán là: $%s + %s = %s$ (nghìn đồng).\n'
        '\\end{enumEX}'
    ) % (
        _fmt_dec(w1), _fmt_dec(p1), _fmt_dec(w2), _fmt_dec(p2), _fmt_dec(w3), _fmt_dec(p3),
        _fmt_dec(w1 * p1), _fmt_dec(w2 * p2), _fmt_dec(w3 * p3), _fmt_dec(sub_tot),
        _fmt_dec(sub_tot), _fmt_dec(vat),
        _fmt_dec(sub_tot), _fmt_dec(vat), _fmt_dec(grand_tot)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
