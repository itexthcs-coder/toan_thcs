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

def bt_dang18_p4_b3_c7_ds6(self):
    # Dạng 18 (Thực tế): Thống kê diện tích và dân số hai địa phương, làm tròn và tính mật độ dân số
    pop1 = randint(1250, 2850) * 1000 + randint(120, 890)
    area1 = Decimal('%d.%d' % (randint(1450, 3200), randint(1, 9)))
    pop2 = randint(1100, 2600) * 1000 + randint(110, 880)
    area2 = Decimal('%d.%d' % (randint(2200, 4800), randint(1, 9)))

    r_pop1 = int(_round_dec(Decimal(pop1), '1E+3'))
    r_pop2 = int(_round_dec(Decimal(pop2), '1E+3'))
    r_area1 = _round_dec(area1, '1')
    r_area2 = _round_dec(area2, '1')

    dens1 = Decimal(pop1) / area1
    dens2 = Decimal(pop2) / area2
    r_dens1 = _round_dec(dens1, '1')
    r_dens2 = _round_dec(dens2, '1')
    comp_txt = 'Địa phương A có mật độ dân số cao hơn địa phương B' if r_dens1 > r_dens2 else ('Địa phương B có mật độ dân số cao hơn địa phương A' if r_dens2 > r_dens1 else 'Hai địa phương có mật độ dân số sau làm tròn xấp xỉ bằng nhau')

    noidungcauhoi = (
        'Số liệu diện tích và dân số của hai địa phương A và B được cho trong bảng sau:\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|}\n'
        '\\hline\n'
        '\\textbf{Địa phương} & \\textbf{Dân số (người)} & \\textbf{Diện tích ($\\text{km}^2$)} \\\\\n'
        '\\hline\n'
        'A & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        'B & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Làm tròn dân số của mỗi địa phương đến hàng nghìn người và diện tích đến hàng đơn vị $\\text{km}^2$.\n'
        '\\item Tính mật độ dân số (số người/$\\text{km}^2$) theo số liệu ban đầu của mỗi địa phương (làm tròn kết quả đến hàng đơn vị) và cho biết địa phương nào có mật độ dân số cao hơn.\n'
        '\\end{enumEX}'
    ) % (_fmt_int_sep(pop1), _fmt_dec_fixed(area1, 1), _fmt_int_sep(pop2), _fmt_dec_fixed(area2, 1))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Kết quả làm tròn:\\\\\n'
        '- Địa phương A: dân số $%s \\approx %s$ (người); diện tích $%s \\approx %s\\text{ (km}^2\\text{)}$.\\\\\n'
        '- Địa phương B: dân số $%s \\approx %s$ (người); diện tích $%s \\approx %s\\text{ (km}^2\\text{)}$.\n'
        '\\item Mật độ dân số (tính theo số liệu ban đầu):\\\\\n'
        '- Địa phương A: $\\dfrac{%s}{%s} = %s\\ldots \\approx %s$ (người/$\\text{km}^2$).\\\\\n'
        '- Địa phương B: $\\dfrac{%s}{%s} = %s\\ldots \\approx %s$ (người/$\\text{km}^2$).\\\\\n'
        'Kết luận: %s.\n'
        '\\end{enumEX}'
    ) % (
        _fmt_int_sep(pop1), _fmt_int_sep(r_pop1), _fmt_dec_fixed(area1, 1), _fmt_dec_fixed(r_area1, 0),
        _fmt_int_sep(pop2), _fmt_int_sep(r_pop2), _fmt_dec_fixed(area2, 1), _fmt_dec_fixed(r_area2, 0),
        _fmt_int_sep(pop1), _fmt_dec_fixed(area1, 1), _fmt_dec_fixed(dens1, 2), _fmt_dec_fixed(r_dens1, 0),
        _fmt_int_sep(pop2), _fmt_dec_fixed(area2, 1), _fmt_dec_fixed(dens2, 2), _fmt_dec_fixed(r_dens2, 0),
        comp_txt
    )
    return _p4_wrap(noidungcauhoi, loigiai)
