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

def bt_dang15_p3_b2_c9_hh7(self):
    # Dạng 15: Trong tam giác nhọn ABC (H nằm giữa B và M), tính tỉ số hay độ dài HC hoặc AB_min
    bh, hm = random.choice([
        (Decimal('1.8'), Decimal('1.4')),
        (Decimal('2.2'), Decimal('1.5')),
        (Decimal('2.4'), Decimal('1.8')),
        (Decimal('1.6'), Decimal('1.3')),
    ])
    mb = bh + hm
    hc = hm + mb
    kq_str = fmt_num(hc)

    noidungcauhoi = ('Cho $\\Delta ABC$ nhọn có đường cao $AH$ và đường trung tuyến $AM$ ($H, M$ thuộc cạnh $BC$). Biết $H$ nằm giữa $B$ và $M$ với $BH = %s\\text{ cm}$ và $HM = %s\\text{ cm}$. Tính độ dài đoạn thẳng $HC$ (theo đơn vị $\\text{cm}$).'
                     % (fmt_num(bh), fmt_num(hm)))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Vì $H$ nằm giữa $B$ và $M$ nên $MB = BH + HM = %s + %s = %s\\text{ cm}$.\\\\\n'
               'Vì $M$ là trung điểm của $BC$ nên $MC = MB = %s\\text{ cm}$.\\\\\n'
               'Do $M$ nằm giữa $H$ và $C$ nên $HC = HM + MC = %s + %s = %s\\text{ cm}$.'
               % (fmt_num(bh), fmt_num(hm), fmt_num(mb), fmt_num(mb), fmt_num(hm), fmt_num(mb), kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
