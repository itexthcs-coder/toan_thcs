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

def bt_dang2_p3_b2_c9_hh7(self):
    # Dạng 2: Đếm số giá trị nguyên của đoạn AM trong tam giác cân ABC khi M nằm giữa B và C (M khác H)
    h, a = random.choice([(3, 7), (4, 9), (5, 11), (4, 10)])
    cnt = a - h - 1
    kq_str = str(cnt)

    noidungcauhoi = ('Cho tam giác cân $ABC$ có $AB = AC = %s\\text{ cm}$ và đường cao $AH = %s\\text{ cm}$ ($H$ nằm giữa $B$ và $C$). Lấy điểm $M$ nằm giữa $B$ và $C$ ($M \\neq H$). Nếu độ dài đoạn thẳng $AM$ (tính theo $\\text{cm}$) là một số nguyên thì có bao nhiêu giá trị có thể có của độ dài $AM$?'
                     % (a, h))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Vì $M \\neq H$ nằm trên cạnh $BC$ và $AH \\perp BC$ nên $AM$ là đường xiên, suy ra $AM > AH = %s\\text{ cm}$.\\\\\n'
               'Mặt khác, vì $M$ nằm giữa $B$ và $C$ ($M \\neq H$) nên một trong hai góc $\\widehat{AMB}, \\widehat{AMC}$ là góc tù (chẳng hạn nếu $M$ nằm giữa $H$ và $C$ thì $\\widehat{AMC}$ tù), suy ra $AM < AB = AC = %s\\text{ cm}$.\\\\\n'
               'Do đó $%s < AM < %s$. Vì $AM \\in \\mathbb{Z}$ nên $AM \\in \\{%s; \\dots; %s\\}$, gồm $%s - %s = %s$ giá trị.'
               % (h, a, h, a, h + 1, a - 1, a - 1, h, cnt))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
