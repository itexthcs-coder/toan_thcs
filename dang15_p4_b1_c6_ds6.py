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

def bt_dang15_p4_b1_c6_ds6(self):
    # Dạng 15: Đổi các số đo thời gian, độ dài, khối lượng về phân số tối giản và tìm cặp bằng nhau
    t1 = random.choice([15, 20, 24, 30, 40, 45, 75, 90])
    f_t1 = Fraction(t1, 60)
    t2 = random.choice([12, 18, 36, 48])
    f_t2 = Fraction(t2, 60)

    cm_v = random.choice([25, 40, 60, 75, 80])
    f_cm = Fraction(cm_v, 100)
    g_v = random.choice([250, 400, 500, 750])
    f_g = Fraction(g_v, 1000)

    noidungcauhoi = (
        'Thực hiện đổi đơn vị và viết các số đo sau dưới dạng phân số tối giản:\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item $%s$ phút và $%s$ phút (theo đơn vị giờ).\n'
        '\\item $%s\\text{ cm}$ (theo đơn vị mét) và $%s\\text{ g}$ (theo đơn vị ki-lô-gam). Hãy cho biết hai phân số tối giản thu được ở câu b) có bằng nhau không?\n'
        '\\end{enumEX}'
        % (t1, t2, cm_v, g_v)
    )

    if f_cm == f_g:
        cmp_b = 'Hai phân số tối giản thu được ở câu b) \\textbf{bằng nhau} vì cùng bằng $\\dfrac{%s}{%s}$.' % (f_cm.numerator, f_cm.denominator)
    else:
        cmp_b = 'Hai phân số tối giản $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ \\textbf{không bằng nhau} vì $%s \\cdot %s = %s \\neq %s \\cdot %s = %s$.' % (f_cm.numerator, f_cm.denominator, f_g.numerator, f_g.denominator, f_cm.numerator, f_g.denominator, f_cm.numerator * f_g.denominator, f_cm.denominator, f_g.numerator, f_cm.denominator * f_g.numerator)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $1$ giờ $= 60$ phút nên:\\\\\n'
        '- $%s$ phút $= \\dfrac{%s}{60} = \\dfrac{%s}{%s}$ giờ (chia tử và mẫu cho $%s$).\\\\\n'
        '- $%s$ phút $= \\dfrac{%s}{60} = \\dfrac{%s}{%s}$ giờ (chia tử và mẫu cho $%s$).\n'
        '\\item Vì $1\\text{ m} = 100\\text{ cm}$ và $1\\text{ kg} = 1000\\text{ g}$ nên:\\\\\n'
        '- $%s\\text{ cm} = \\dfrac{%s}{100} = \\dfrac{%s}{%s}\\text{ m}$ (chia tử và mẫu cho $%s$).\\\\\n'
        '- $%s\\text{ g} = \\dfrac{%s}{1000} = \\dfrac{%s}{%s}\\text{ kg}$ (chia tử và mẫu cho $%s$).\\\\\n'
        '%s\n'
        '\\end{enumEX}'
        % (t1, t1, f_t1.numerator, f_t1.denominator, math.gcd(t1, 60), t2, t2, f_t2.numerator, f_t2.denominator, math.gcd(t2, 60), cm_v, cm_v, f_cm.numerator, f_cm.denominator, math.gcd(cm_v, 100), g_v, g_v, f_g.numerator, f_g.denominator, math.gcd(g_v, 1000), cmp_b)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
