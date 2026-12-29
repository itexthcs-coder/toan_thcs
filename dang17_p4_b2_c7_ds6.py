# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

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

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _fmt_mixed(f):
    f = Fraction(f)
    q = f.numerator // f.denominator
    r = f.numerator % f.denominator
    if r == 0:
        return str(q)
    return '%s\\dfrac{%s}{%s}' % (q, r, f.denominator)

def _fmt_dec(val):
    if isinstance(val, Fraction):
        d = Decimal(val.numerator) / Decimal(val.denominator)
    elif isinstance(val, Decimal):
        d = val
    else:
        d = Decimal(str(val))
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    return s.replace('.', ',')

def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang17_p4_b2_c7_ds6(self):
    # Dạng 17 (Thực tế): Chênh lệch nhiệt độ Bắc Cực - Nam Cực và làm tan băng (mở rộng Vận dụng 1 & Bài 7.10)
    t_arc = -Fraction(random.choice([32, 34, 38]), 10)
    t_ant = -Fraction(random.choice([482, 493, 514]), 10)
    diff_pole = t_arc - t_ant

    t_ice = -Fraction(random.choice([45, 54, 63]), 10)
    rate_melt = Fraction(random.choice([5, 6, 9]), 10)
    t_melt = (-t_ice) / rate_melt

    noidungcauhoi = ('''Giải quyết hai tình huống thực tế về nhiệt độ sau:
\\begin{enumEX}[a)]{1}
\\item Nhiệt độ trung bình năm ở Bắc Cực là $%s^\\circ\\text{C}$, ở Nam Cực là $%s^\\circ\\text{C}$. Cho biết nhiệt độ trung bình năm ở nơi nào cao hơn và cao hơn bao nhiêu độ C?
\\item Một khối nước đá đang ở $%s^\\circ\\text{C}$. Cứ mỗi phút nhiệt độ của khối nước đá tăng thêm $%s^\\circ\\text{C}$. Hỏi sau bao nhiêu phút thì khối nước đá đạt tới $0^\\circ\\text{C}$ để bắt đầu tan chảy?
\\end{enumEX}''' % (_fmt_dec(t_arc), _fmt_dec(t_ant), _fmt_dec(t_ice), _fmt_dec(rate_melt)))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Vì $%s > %s$ nên nhiệt độ trung bình năm ở Bắc Cực cao hơn ở Nam Cực.\\\\
Bắc Cực cao hơn Nam Cực là: $%s - (%s) = %s + %s = %s^\\circ\\text{C}$.
\\item Nhiệt độ cần tăng thêm là $0 - (%s) = %s^\\circ\\text{C}$.\\\\
Thời gian cần để khối nước đá bắt đầu tan chảy là: $%s : %s = %s$ (phút).
\\end{enumEX}''' % (
        _fmt_dec(t_arc), _fmt_dec(t_ant),
        _fmt_dec(t_arc), _fmt_dec(t_ant), _fmt_dec(t_arc), _fmt_dec(-t_ant), _fmt_dec(diff_pole),
        _fmt_dec(t_ice), _fmt_dec(-t_ice), _fmt_dec(-t_ice), _fmt_dec(rate_melt), _fmt_dec(t_melt)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
