# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        if val == 0:
            return '0'
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%g' % round(val, 6))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    if isinstance(val, (Rational, frac)):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang12_p3_b2_c9_hh7(self):
    # Dạng 12: Tìm tổng MB + MC_min với MC nguyên nhỏ nhất khi M nằm trên tia phân giác góc xOy
    ma = random.choice([Decimal('2.4'), Decimal('3.2'), Decimal('3.6'), Decimal('4.3')])
    mc_min = int(ma) + 1
    ans = Decimal(mc_min) + ma
    kq_str = fmt_num(ans)

    noidungcauhoi = ('Cho góc nhọn $\\widehat{xOy}$. Lấy điểm $M$ nằm trên tia phân giác của $\\widehat{xOy}$ ($M \\neq O$), kẻ $MA \\perp Ox$ ($A \\in Ox$) và $MB \\perp Oy$ ($B \\in Oy$) biết $MA = %s\\text{ cm}$. Lấy điểm $C \\in Ox$ ($C \\neq A$) sao cho độ dài $MC$ (tính theo $\\text{cm}$) là một số nguyên nhỏ nhất có thể. Tính tổng $MB + MC$ (theo đơn vị $\\text{cm}$).'
                     % fmt_num(ma))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Hai tam giác vuông $\\Delta OMA$ và $\\Delta OMB$ có $OM$ chung và $\\widehat{MOA} = \\widehat{MOB}$ (vì $OM$ là tia phân giác), suy ra $\\Delta OMA = \\Delta OMB$ (cạnh huyền - góc nhọn), do đó $MB = MA = %s\\text{ cm}$.\\\\\n'
               'Vì $MA$ là đường vuông góc còn $MC$ là đường xiên kẻ từ $M$ đến $Ox$ ($C \\neq A$) nên $MC > MA = %s\\text{ cm}$.\\\\\n'
               'Vì $MC$ là số nguyên nhỏ nhất nên $MC = %s\\text{ cm}$.\\\\\n'
               'Vậy $MB + MC = %s + %s = %s\\text{ cm}$.'
               % (fmt_num(ma), fmt_num(ma), mc_min, fmt_num(ma), mc_min, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
