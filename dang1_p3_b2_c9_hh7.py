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

def bt_dang1_p3_b2_c9_hh7(self):
    # Dạng 1: Xác định thứ tự độ dài đường vuông góc và ba đường xiên cùng phía -> tính tổng hoặc hiệu
    d1, d2, d3, d4 = random.choice([
        (Decimal('2.4'), Decimal('3.1'), Decimal('4.5'), Decimal('5.8')),
        (Decimal('3.2'), Decimal('4.1'), Decimal('5.3'), Decimal('6.7')),
        (Decimal('2.5'), Decimal('3.6'), Decimal('4.8'), Decimal('6.2')),
        (Decimal('3.5'), Decimal('4.2'), Decimal('5.6'), Decimal('7.4')),
    ])
    vals = [d3, d1, d4, d2]
    random.shuffle(vals)
    ans = d4 - d1
    kq_str = fmt_num(ans)

    noidungcauhoi = ('Từ điểm $A$ nằm ngoài đường thẳng $d$, kẻ đường vuông góc $AH$ ($H \\in d$). Trên một tia gốc $H$ nằm trên $d$, lấy ba điểm $M, N, P$ sao cho $HM < HN < HP$. Biết độ dài bốn đoạn thẳng $AH, AM, AN, AP$ (không theo đúng thứ tự) là $%s\\text{ cm}$; $%s\\text{ cm}$; $%s\\text{ cm}$; $%s\\text{ cm}$. Tính hiệu $AP - AH$ (theo đơn vị $\\text{cm}$).'
                     % (fmt_num(vals[0]), fmt_num(vals[1]), fmt_num(vals[2]), fmt_num(vals[3])))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Vì $AH$ là đường vuông góc còn $AM, AN, AP$ là các đường xiên với $HM < HN < HP$ trên cùng một tia gốc $H$, ta có $AH < AM < AN < AP$.\\\\\n'
               'Sắp xếp bốn độ dài theo thứ tự tăng dần: $%s < %s < %s < %s$.\\\\\n'
               'Do đó $AH = %s\\text{ cm}$ và $AP = %s\\text{ cm}$.\\\\\n'
               'Vậy $AP - AH = %s - %s = %s\\text{ cm}$.'
               % (fmt_num(d1), fmt_num(d2), fmt_num(d3), fmt_num(d4),
                  fmt_num(d1), fmt_num(d4), fmt_num(d4), fmt_num(d1), kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
