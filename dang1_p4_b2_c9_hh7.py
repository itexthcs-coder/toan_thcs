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

def bt_dang1_p4_b2_c9_hh7(self):
    alpha = random.choice([42, 48, 56, 64])
    mah = 90 - alpha
    ah, am = random.choice([
        (Decimal('3.6'), Decimal('5.4')),
        (Decimal('4.5'), Decimal('6.5')),
        (Decimal('5.2'), Decimal('7.4')),
        (Decimal('4.8'), Decimal('6.8')),
    ])
    S = am + ah
    diff = am - ah

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-0.8,0);\n'
        '\\coordinate (R) at (4.2,0);\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (M) at (3.0,0);\n'
        '\\coordinate (A) at (0,2.5);\n'
        '\\draw[line width=1pt] (L)--(R) (A)--(H) (A)--(M);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\node[above right] at (R) {$d$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Từ điểm $A$ nằm ngoài đường thẳng $d$, kẻ đường vuông góc $AH$ ($H \\in d$) và đường xiên $AM$ ($M \\in d, M \\neq H$). Biết $\\widehat{AMH} = %s^{\\circ}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh $AH < AM$ bằng cách sử dụng quan hệ giữa góc và cạnh đối diện trong $\\Delta AHM$.\n'
        '\\item Tính số đo $\\widehat{MAH}$. Biết thêm tổng độ dài $AM + AH = %s\\text{ cm}$ và hiệu $AM - AH = %s\\text{ cm}$, tìm khoảng cách từ điểm $A$ đến đường thẳng $d$ và độ dài đường xiên $AM$.\n'
        '\\end{enumEX}'
        % (alpha, tikz, fmt_num(S), fmt_num(diff))
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xét $\\Delta AHM$ vuông tại $H$ (vì $AH \\perp d$ tại $H$).\\\\\n'
        'Vì $\\widehat{AHM} = 90^{\\circ}$ là góc lớn nhất của $\\Delta AHM$ (hai góc còn lại $\\widehat{AMH}$ và $\\widehat{MAH}$ là góc nhọn nên nhỏ hơn $90^{\\circ}$), theo định lí quan hệ giữa góc và cạnh đối diện, cạnh $AM$ đối diện với góc vuông $\\widehat{AHM}$ lớn hơn cạnh $AH$ đối diện với góc nhọn $\\widehat{AMH}$.\\\\\n'
        'Vậy $AH < AM$.\n'
        '\\item Trong $\\Delta AHM$ vuông tại $H$, ta có $\\widehat{MAH} = 90^{\\circ} - \\widehat{AMH} = 90^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\\n'
        'Từ $AM + AH = %s\\text{ cm}$ và $AM - AH = %s\\text{ cm}$, ta tính được:\\\\\\\\\n'
        'Độ dài đường xiên: $AM = \\dfrac{%s + %s}{2} = %s\\text{ cm}$;\\\\\n'
        'Khoảng cách từ $A$ đến $d$: $AH = \\dfrac{%s - %s}{2} = %s\\text{ cm}$.\n'
        '\\end{enumEX}'
        % (alpha, mah, fmt_num(S), fmt_num(diff), fmt_num(S), fmt_num(diff), fmt_num(am), fmt_num(S), fmt_num(diff), fmt_num(ah))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
