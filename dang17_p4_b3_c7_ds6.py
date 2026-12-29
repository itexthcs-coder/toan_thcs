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

def bt_dang17_p4_b3_c7_ds6(self):
    # Dạng 17 (Thực tế + TikZ): Lát gạch mảnh sân hình chữ nhật có góc khuyết, tính và làm tròn số viên gạch
    L = Decimal('%d.%d' % (randint(9, 14), randint(2, 8)))
    W = Decimal('%d.%d' % (randint(6, 8), randint(2, 8)))
    c1 = Decimal('%d.%d' % (randint(2, 3), randint(1, 5)))
    c2 = Decimal('%d.%d' % (randint(1, 2), randint(2, 8)))
    area = L * W - c1 * c2
    area_r1 = _round_dec(area, '0.1')
    tile_area = Decimal('0.25')  # gạch vuông 0,5 m x 0,5 m
    tiles_exact = area / tile_area
    tiles_round = _round_dec(tiles_exact, '1')
    price_tile = random.choice([28500, 31500, 34200])
    r_price = int(_round_dec(Decimal(price_tile), '1E+3'))
    est_cost = int(tiles_round) * r_price

    sL, sW, sc1, sc2 = _fmt_dec_exact(L), _fmt_dec_exact(W), _fmt_dec_exact(c1), _fmt_dec_exact(c2)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) -- (5.5,0) -- (5.5,1.8) -- (3.9,1.8) -- (3.9,3.0) -- (0,3.0) -- cycle;\n'
        '\\draw[line width=1pt, dashed] (3.9,3.0) -- (5.5,3.0) -- (5.5,1.8);\n'
        '\\node[below=3pt] at (2.75,0) {$%s\\text{ m}$};\n'
        '\\node[left=3pt] at (0,1.5) {$%s\\text{ m}$};\n'
        '\\node[above=2pt] at (4.7,3.0) {$%s\\text{ m}$};\n'
        '\\node[right=3pt] at (5.5,2.4) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (sL, sW, sc1, sc2)

    noidungcauhoi = (
        'Một mảnh sân có dạng hình chữ nhật dài $%s\\text{ m}$, rộng $%s\\text{ m}$ bị cắt mất một góc hình chữ nhật kích thước $%s\\text{ m} \\times %s\\text{ m}$ như hình vẽ:\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính diện tích phần sân cần lát gạch (làm tròn kết quả đến hàng phần mười mét vuông).\n'
        '\\item Người ta dùng loại gạch hình vuông có diện tích mỗi viên là $0,25\\text{ m}^2$ (cạnh $0,5\\text{ m}$), giá $%s$ đồng/viên. Tính số viên gạch cần dùng theo diện tích chính xác (làm tròn đến hàng đơn vị) rồi ước lượng tiền mua gạch bằng cách làm tròn giá một viên gạch đến hàng nghìn đồng.\n'
        '\\end{enumEX}'
    ) % (sL, sW, sc1, sc2, tikz, _fmt_int_sep(price_tile))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Diện tích hình chữ nhật lớn là $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        'Diện tích phần góc bị cắt là $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        'Diện tích phần sân cần lát gạch là $%s - %s = %s\\text{ (m}^2\\text{)}$, làm tròn đến hàng phần mười được $%s\\text{ m}^2$.\n'
        '\\item Số viên gạch tính theo diện tích chính xác là $%s : 0,25 = %s$, làm tròn đến hàng đơn vị được $%s$ viên.\\\\\n'
        'Làm tròn giá một viên gạch đến hàng nghìn đồng: $%s \\approx %s$ (đồng).\\\\\n'
        'Tiền mua gạch ước lượng khoảng: $%s \\cdot %s = %s$ (đồng).\n'
        '\\end{enumEX}'
    ) % (
        sL, sW, _fmt_dec_exact(L * W),
        sc1, sc2, _fmt_dec_exact(c1 * c2),
        _fmt_dec_exact(L * W), _fmt_dec_exact(c1 * c2), _fmt_dec_exact(area), _fmt_dec_fixed(area_r1, 1),
        _fmt_dec_exact(area), _fmt_dec_exact(tiles_exact), _fmt_dec_fixed(tiles_round, 0),
        _fmt_int_sep(price_tile), _fmt_int_sep(r_price),
        _fmt_dec_fixed(tiles_round, 0), _fmt_int_sep(r_price), _fmt_int_sep(est_cost)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
