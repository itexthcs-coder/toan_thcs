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

def bt_dang1_p4_b1_c4_hh6(self):
    t = random.choice([25, 35, 40, 45, 50, 55, 65, 70])
    a_dec = Decimal(str(t)) / Decimal('10')
    a_str = fmt_num(a_dec)
    cv_tgd = fmt_num(Decimal('3') * a_dec)
    cv_hv = fmt_num(Decimal('4') * a_dec)
    tong_cv = fmt_num(Decimal('7') * a_dec)
    dt_hv = fmt_num(a_dec * a_dec)

    noidungcauhoi = (
        'Cho hình tam giác đều $ABC$ và hình vuông $DEFG$ có cùng độ dài cạnh bằng $%s\\text{ cm}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nêu nhận xét về các cạnh và số đo mỗi góc của tam giác đều $ABC$ và hình vuông $DEFG$.\n'
        '\\item Tính tổng chu vi của hai hình trên theo hai cách khác nhau.\n'
        '\\item Tính hiệu giữa một góc của hình vuông $DEFG$ và một góc của tam giác đều $ABC$, rồi tính diện tích của hình vuông $DEFG$.\n'
        '\\end{enumEX}' % (a_str)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tam giác đều $ABC$ có ba cạnh bằng nhau ($AB = BC = CA = %s\\text{ cm}$) và ba góc bằng nhau, mỗi góc bằng $60^\\circ$.\\\\\n'
        'Hình vuông $DEFG$ có bốn cạnh bằng nhau ($DE = EF = FG = GD = %s\\text{ cm}$), bốn góc bằng nhau và mỗi góc bằng $90^\\circ$.\n'
        '\\item \\textbf{Cách 1 (tính chu vi từng hình rồi cộng lại):}\\\\\n'
        'Chu vi tam giác đều $ABC$ là: $3 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Chu vi hình vuông $DEFG$ là: $4 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Tổng chu vi của cả hai hình là: $%s + %s = %s\\text{ (cm)}$.\\\\\n'
        '\\textbf{Cách 2 (tính tổng số cạnh nhân độ dài một cạnh):}\\\\\n'
        'Tổng số cạnh bằng nhau của cả hai hình là $3 + 4 = 7$ (cạnh).\\\\\n'
        'Tổng chu vi của cả hai hình là: $7 \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\item Hiệu số đo giữa một góc hình vuông và một góc tam giác đều là: $90^\\circ - 60^\\circ = 30^\\circ$.\\\\\n'
        'Diện tích hình vuông $DEFG$ là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}' % (a_str, a_str, a_str, cv_tgd, a_str, cv_hv, cv_tgd, cv_hv, tong_cv, a_str, tong_cv, a_str, a_str, dt_hv)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
