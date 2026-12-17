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

def bt_dang14_p3_b2_c9_hh7(self):
    # Dạng 14: Cho chu vi và cạnh đáy tam giác cân ABC -> tìm giá trị nguyên lớn nhất của AM (M giữa B và C)
    P, b, a_side = random.choice([
        (Decimal('18.4'), Decimal('6.2'), Decimal('6.1')),
        (Decimal('21.2'), Decimal('6.8'), Decimal('7.2')),
        (Decimal('23.6'), Decimal('7.4'), Decimal('8.1')),
        (Decimal('16.6'), Decimal('5.8'), Decimal('5.4')),
    ])
    ans = int(a_side)
    kq_str = str(ans)

    noidungcauhoi = ('Cho $\\Delta ABC$ cân tại $A$ có chu vi bằng $%s\\text{ cm}$ và cạnh đáy $BC = %s\\text{ cm}$. Lấy điểm $M$ tùy ý nằm giữa $B$ và $C$. Nếu độ dài đoạn thẳng $AM$ (tính theo $\\text{cm}$) là một số nguyên thì giá trị lớn nhất có thể của $AM$ bằng bao nhiêu?'
                     % (fmt_num(P), fmt_num(b)))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Vì $\\Delta ABC$ cân tại $A$ nên độ dài hai cạnh bên là $AB = AC = \\dfrac{%s - %s}{2} = %s\\text{ cm}$.\\\\\n'
               'Với mọi điểm $M$ nằm giữa $B$ và $C$, ta luôn có $AM < AB = %s\\text{ cm}$ (nếu $AM \\perp BC$ thì $AM < AB$; nếu không, một trong hai góc $\\widehat{AMB}, \\widehat{AMC}$ là góc tù nên $AM < AB$).\\\\\n'
               'Vì $AM$ là số nguyên và $AM < %s$ nên giá trị lớn nhất có thể của $AM$ là $%s$.'
               % (fmt_num(P), fmt_num(b), fmt_num(a_side), fmt_num(a_side), fmt_num(a_side), ans))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
