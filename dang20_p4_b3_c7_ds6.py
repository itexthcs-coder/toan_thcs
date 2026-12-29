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

def bt_dang20_p4_b3_c7_ds6(self):
    # Dạng 20 (Thực tế): Theo dõi điện năng tiêu thụ trong tháng, ước lượng và tính chính xác tiền điện
    while True:
        kwh = Decimal('%d.%d' % (randint(165, 345), randint(1, 9)))
        if (kwh * 100) % 30 != 0:
            break
    price = random.choice([2340, 2480, 2620, 2760])
    avg_day = kwh / Decimal(30)
    r_avg_2 = _round_dec(avg_day, '0.01')

    r_kwh_10 = _round_dec(kwh, '1E+1')
    r_price_100 = int(_round_dec(Decimal(price), '1E+2'))
    est_bill = int(r_kwh_10) * r_price_100

    exact_bill = kwh * Decimal(price)
    r_bill_thous = int(_round_dec(exact_bill, '1E+3'))

    skwh = _fmt_dec_fixed(kwh, 1)
    noidungcauhoi = (
        'Trong một tháng ($30$ ngày), gia đình bác Bình tiêu thụ hết $%s\\text{ kWh}$ điện với đơn giá bình quân là $%s$ đồng/kWh.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính lượng điện tiêu thụ trung bình mỗi ngày của gia đình bác Bình (làm tròn kết quả đến hàng phần trăm kWh).\n'
        '\\item Hãy ước lượng số tiền điện tháng đó bằng cách làm tròn lượng điện tiêu thụ đến hàng chục và đơn giá đến hàng trăm; sau đó tính số tiền điện chính xác phải trả và làm tròn đến hàng nghìn đồng.\n'
        '\\end{enumEX}'
    ) % (skwh, _fmt_int_sep(price))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lượng điện tiêu thụ trung bình mỗi ngày là:\\\\\n'
        '$%s : 30 = %s\\ldots \\approx %s\\text{ (kWh)}$.\n'
        '\\item Ước lượng tiền điện:\\\\\n'
        'Làm tròn lượng điện đến hàng chục: $%s \\approx %s\\text{ (kWh)}$; làm tròn đơn giá đến hàng trăm: $%s \\approx %s$ (đồng).\\\\\n'
        'Số tiền điện ước lượng khoảng: $%s \\cdot %s = %s$ (đồng).\\\\\n'
        'Số tiền điện chính xác là: $%s \\cdot %s = %s$ (đồng), làm tròn đến hàng nghìn đồng được $%s$ đồng.\n'
        '\\end{enumEX}'
    ) % (
        skwh, _fmt_dec_fixed(avg_day, 4), _fmt_dec_fixed(r_avg_2, 2),
        skwh, _fmt_dec_fixed(r_kwh_10, 0), _fmt_int_sep(price), _fmt_int_sep(r_price_100),
        _fmt_dec_fixed(r_kwh_10, 0), _fmt_int_sep(r_price_100), _fmt_int_sep(est_bill),
        skwh, _fmt_int_sep(price), _fmt_dec_exact(exact_bill), _fmt_int_sep(r_bill_thous)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
