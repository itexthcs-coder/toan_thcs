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

def _fmt_dec_int_p10(num, pow10):
    sign = '-' if num < 0 else ''
    a = abs(num)
    d = 10 ** pow10
    ip = a // d
    fp = a % d
    if fp == 0:
        return '%s%s' % (sign, ip)
    fp_str = str(fp).zfill(pow10).rstrip('0')
    if not fp_str:
        return '%s%s' % (sign, ip)
    return '%s%s,%s' % (sign, ip, fp_str)

def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang5_p4_b1_c7_ds6(self):
    # Dạng 5: Phát hiện và sửa ba lỗi sai thường gặp về phân số thập phân, số đối và so sánh số âm
    n_k = random.choice([15, 25, 35, 45])
    s_k_ok = _fmt_dec_int_p10(-n_k, 3)
    s_k_err = _fmt_dec_int_p10(-n_k, 2)

    d_opp = random.choice([3, 6, 8])
    s_opp_ok = '0,0%s' % d_opp
    s_opp_neg = '-' + s_opp_ok
    s_opp_err = '-0,%s' % d_opp

    ip = random.choice([5, 7, 9])
    d_big = random.choice([6, 7, 8])
    d_sm = random.choice([12, 23, 34])
    s_c1 = '-%s,%s' % (ip, d_big)
    s_c2 = '-%s,%s' % (ip, d_sm)

    noidungcauhoi = ('''Trong một bài kiểm tra, bạn Bình đã làm ba câu như sau:\\\\
(1) $\\dfrac{-%s}{1\\,000} = %s$;\\quad (2) Số đối của $%s$ là $%s$;\\quad (3) Vì $%s < %s$ nên $%s > %s$.
\\begin{enumEX}[a)]{1}
\\item Hãy chỉ ra lỗi sai trong từng kết luận của bạn Bình.
\\item Trình bày lại lời giải đúng cho cả ba câu trên.
\\end{enumEX}''' % (n_k, s_k_err, s_opp_neg, s_opp_err, d_big, d_sm, s_c1, s_c2))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Chỉ ra các lỗi sai:\\\\
Ở câu (1): Bạn Bình đã viết thiếu một chữ số $0$ ở hàng phần mười (mẫu $1\\,000$ cần có $3$ chữ số ở phần thập phân).\\\\
Ở câu (2): Bạn Bình chưa đổi dấu số âm sang số dương và lại bỏ mất chữ số $0$ ở hàng phần mười.\\\\
Ở câu (3): Bạn Bình đã so sánh sai hai phần thập phân ($%s > %s0$, không phải $%s < %s$), đồng thời quên quy tắc đảo chiều bất đẳng thức khi xét số âm.
\\item Lời giải đúng:\\\\
(1) $\\dfrac{-%s}{1\\,000} = %s$.\\\\
(2) Số đối của $%s$ là $%s$.\\\\
(3) Ta có $%s,%s0 > %s,%s$, suy ra $%s < %s$.
\\end{enumEX}''' % (
        d_big, d_sm, d_big, d_sm,
        n_k, s_k_ok, s_opp_neg, s_opp_ok, ip, d_big, ip, d_sm, s_c1, s_c2
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
