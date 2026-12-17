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

def bt_dang19_p4_b2_c9_hh7(self):
    h, a = random.choice([
        (Decimal('3.2'), Decimal('5.4')),
        (Decimal('3.6'), Decimal('6.2')),
        (Decimal('4.0'), Decimal('6.8')),
    ])
    L1 = h - Decimal('0.5')
    L2 = a

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (H) at (2.0,0);\n'
        '\\coordinate (M) at (2.9,0);\n'
        '\\coordinate (C) at (4.0,0);\n'
        '\\coordinate (A) at (2.0,2.7);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (A)--(M);\n'
        '\\draw[line width=1pt] (2.25,0)--(2.25,0.25)--(2,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một cổng trại hình tam giác cân $ABC$ ($AB = AC = %s\\text{ m}$) có đường cao $AH = %s\\text{ m}$ ($H$ nằm giữa $B$ và $C$). Người ta muốn căng một dây đèn từ đỉnh $A$ tới một điểm $M$ nằm giữa $H$ và $C$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh $AH < AM < AC$.\n'
        '\\item Ban tổ chức có hai cuộn dây dài lần lượt là $L_1 = %s\\text{ m}$ và $L_2 = %s\\text{ m}$. Hỏi cuộn dây nào luôn đủ dài để căng thẳng từ $A$ đến $M$ (với mọi $M$ nằm giữa $H$ và $C$), cuộn dây nào không thể căng tới $M$? Vì sao?\n'
        '\\end{enumEX}'
        % (fmt_num(a), fmt_num(h), tikz, fmt_num(L1), fmt_num(L2))
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $M$ nằm giữa $H$ và $C$ nên $M \\neq H$. Từ $A$ đến $BC$, $AH$ là đường vuông góc còn $AM$ là đường xiên nên $AH < AM$.\\\\\n'
        'Trong $\\Delta AHM$ vuông tại $H$, góc $\\widehat{AMH}$ là góc nhọn nên góc kề bù $\\widehat{AMC}$ là góc tù. Trong $\\Delta AMC$ tù tại $M$, cạnh $AC$ đối diện góc tù là cạnh lớn nhất nên $AM < AC$.\\\\\n'
        'Vậy $AH < AM < AC$.\n'
        '\\item Theo câu a), với mọi điểm $M$ nằm giữa $H$ và $C$ ta luôn có $%s\\text{ m} < AM < %s\\text{ m}$.\\\\\n'
        '- Cuộn dây $L_1 = %s\\text{ m} < %s\\text{ m} < AM$, nên cuộn $L_1$ luôn ngắn hơn khoảng cách $AM$ và không thể căng tới $M$.\\\\\n'
        '- Cuộn dây $L_2 = %s\\text{ m} > AM$, nên cuộn $L_2$ luôn đủ dài để căng thẳng từ $A$ đến mọi điểm $M$ nằm giữa $H$ và $C$.\n'
        '\\end{enumEX}'
        % (fmt_num(h), fmt_num(a), fmt_num(L1), fmt_num(h), fmt_num(L2))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
