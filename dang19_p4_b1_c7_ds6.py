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

def bt_dang19_p4_b1_c7_ds6(self):
    # Dạng 19 (Thực tế): Thành tích thi đấu bơi lội của 5 vận động viên so với kỷ lục chuẩn
    nA = -random.choice([7, 9])             # /20 -> -0,35 or -0,45
    vA = nA * 5
    vB = -random.choice([42, 48])           # -0,42 or -0,48 -> distinct from vA!
    while vB == vA:
        vB = -random.choice([42, 48, 52])
    nC = -random.choice([3, 6])             # /10 -> -0,3 or -0,6
    vC = nC * 10
    vD = 0
    vE = random.choice([18, 25, 32])        # +0,18..+0,32

    sA, sB, sC, sE = _fmt_dec_int_p10(vA, 2), _fmt_dec_int_p10(vB, 2), _fmt_dec_int_p10(vC, 2), _fmt_dec_int_p10(vE, 2)
    runners = [
        ('An', vA, '$\\dfrac{%s}{20}$' % nA, sA),
        ('Bình', vB, '$%s$' % sB, sB),
        ('Cường', vC, '$\\dfrac{%s}{10}$' % nC, sC),
        ('Dũng', vD, '$0$', '0'),
        ('Hải', vE, '$+%s$' % sE, sE)
    ]
    ranked = sorted(runners, key=lambda r: r[1])

    noidungcauhoi = ('''Trong giải bơi lội học sinh, độ chênh lệch thời gian về đích của năm vận động viên so với mức chuẩn quốc gia được ghi lại như sau (số âm là nhanh hơn chuẩn, số dương là chậm hơn chuẩn): An $\\dfrac{%s}{20}\\text{ s}$; Bình $%s\\text{ s}$; Cường $\\dfrac{%s}{10}\\text{ s}$; Dũng $0\\text{ s}$ và Hải $+%s\\text{ s}$.
\\begin{enumEX}[a)]{1}
\\item Đổi các kết quả về dạng số thập phân và cho biết những vận động viên nào đạt mức chuẩn (thời gian chênh lệch $\\le 0$).
\\item Xếp hạng thành tích của năm vận động viên từ giải Nhất (nhanh nhất) đến hạng năm.
\\end{enumEX}''' % (nA, sB, nC, sE))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đổi sang số thập phân: An đạt $\\dfrac{%s}{20} = \\dfrac{%s}{100} = %s\\text{ s}$; Cường đạt $\\dfrac{%s}{10} = %s\\text{ s}$.\\\\
Những vận động viên đạt mức chuẩn (chênh lệch $\\le 0$) gồm: An, Bình, Cường và Dũng.
\\item So sánh năm số: $%s < %s < %s < %s < %s$.\\\\
Vậy thứ tự xếp hạng từ Nhất đến năm là: %s.
\\end{enumEX}''' % (
        nA, vA, sA, nC, sC,
        ranked[0][3], ranked[1][3], ranked[2][3], ranked[3][3], ranked[4][3],
        ', '.join('%s (%s s)' % (r[0], r[3]) for r in ranked)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
