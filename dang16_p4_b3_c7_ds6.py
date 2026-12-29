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

def bt_dang16_p4_b3_c7_ds6(self):
    # Dạng 16 (Thực tế): Dự toán mua sắm vật tư trang trí lớp học và đối chiếu ngân sách
    items = [
        ('giấy màu', randint(18, 25), random.choice([4800, 5200, 5400])),
        ('dây ruy băng', randint(6, 10), random.choice([8700, 9300, 10400])),
        ('bộ bóng bay', randint(4, 8), random.choice([24600, 25400, 29800])),
        ('bút dạ màu', randint(5, 9), random.choice([11800, 12300, 14700]))
    ]
    exact_sum = sum(q * p for _, q, p in items)
    r_prices = [int(_round_dec(Decimal(p), '1E+3')) for _, _, p in items]
    est_sum = sum(items[i][1] * r_prices[i] for i in range(4))
    enough = random.choice([True, False])
    if enough:
        fund = ((max(exact_sum, est_sum) + 19999) // 10000) * 10000
    else:
        fund = ((min(exact_sum, est_sum) - 12000) // 10000) * 10000
    diff = abs(fund - exact_sum)

    rows = []
    for name, q, p in items:
        rows.append('%s & %d & %s \\\\' % (name.capitalize(), q, _fmt_int_sep(p)))

    noidungcauhoi = (
        'Để trang trí lớp học dịp lễ, lớp 6A có quỹ $%s$ đồng và dự định mua các vật tư theo bảng dưới đây:\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|}\n'
        '\\hline\n'
        '\\textbf{Mặt hàng} & \\textbf{Số lượng} & \\textbf{Đơn giá (đồng)} \\\\\n'
        '\\hline\n'
        '%s\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bằng cách làm tròn đơn giá mỗi mặt hàng đến hàng nghìn đồng, hãy ước lượng tổng số tiền lớp 6A phải trả.\n'
        '\\item Tính tổng số tiền chính xác phải trả và cho biết quỹ lớp có đủ tiền mua hết số vật tư đó không (thừa hay thiếu bao nhiêu đồng)?\n'
        '\\end{enumEX}'
    ) % (_fmt_int_sep(fund), '\n\\hline\n'.join(rows))

    est_terms = ' + '.join('%d \\cdot %s' % (items[i][1], _fmt_int_sep(r_prices[i])) for i in range(4))
    ex_terms = ' + '.join('%d \\cdot %s' % (items[i][1], _fmt_int_sep(items[i][2])) for i in range(4))
    status_txt = ('Vì $%s > %s$ nên quỹ lớp đủ tiền mua và còn thừa $%s - %s = %s$ (đồng).' % (
        _fmt_int_sep(fund), _fmt_int_sep(exact_sum), _fmt_int_sep(fund), _fmt_int_sep(exact_sum), _fmt_int_sep(diff)
    )) if enough else ('Vì $%s < %s$ nên quỹ lớp không đủ tiền mua và còn thiếu $%s - %s = %s$ (đồng).' % (
        _fmt_int_sep(fund), _fmt_int_sep(exact_sum), _fmt_int_sep(exact_sum), _fmt_int_sep(fund), _fmt_int_sep(diff)
    ))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Làm tròn đơn giá đến hàng nghìn: %s.\\\\\n'
        'Tổng số tiền ước lượng là: $%s = %s$ (đồng).\n'
        '\\item Tổng số tiền chính xác phải trả là: $%s = %s$ (đồng).\\\\\n'
        '%s\n'
        '\\end{enumEX}'
    ) % (
        '; '.join('%s: $%s \\approx %s$' % (items[i][0], _fmt_int_sep(items[i][2]), _fmt_int_sep(r_prices[i])) for i in range(4)),
        est_terms, _fmt_int_sep(est_sum),
        ex_terms, _fmt_int_sep(exact_sum),
        status_txt
    )
    return _p4_wrap(noidungcauhoi, loigiai)
