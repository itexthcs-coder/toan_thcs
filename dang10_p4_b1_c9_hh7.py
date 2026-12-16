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

def bt_dang10_p4_b1_c9_hh7(self):
    alpha = random.choice([32, 38, 42])
    beta = random.choice([48, 54, 58])
    acb = 90 - alpha
    acd = 90 - beta
    bad = alpha + beta
    bcd = acb + acd

    cmp_ab_bc = 'BC < AB' if alpha < acb else 'AB < BC'
    cmp_ad_dc = 'CD < AD' if beta < acd else 'AD < CD'

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (C) at (4.6,0);\n'
        '\\coordinate (B) at (3.2,2.1);\n'
        '\\coordinate (D) at (1.3,-2.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C);\n'
        '\\fill (A) circle (1pt) node[left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tứ giác $ABCD$ có $\\widehat{B} = \\widehat{D} = 90^{\\circ}$. Biết $\\widehat{BAC} = %s^{\\circ}$ và $\\widehat{CAD} = %s^{\\circ}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo $\\widehat{BCA}$ và $\\widehat{ACD}$, từ đó sắp xếp thứ tự độ dài các cạnh trong mỗi tam giác $\\Delta ABC$ và $\\Delta ADC$.\n'
        '\\item Chứng minh chu vi tứ giác $ABCD$ nhỏ hơn $4 \\cdot AC$.\n'
        '\\end{enumEX}'
        % (alpha, beta, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong $\\Delta ABC$ vuông tại $B$, hai góc nhọn phụ nhau nên:\\\\\n'
        '$\\widehat{BCA} = 90^{\\circ} - \\widehat{BAC} = 90^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\\n'
        'Vì $\\widehat{B} = 90^{\\circ}$ là góc lớn nhất và so sánh hai góc nhọn ở trên, ta sắp xếp được thứ tự ba cạnh của $\\Delta ABC$ là: $%s < AC$.\\\\\n'
        'Tương tự, trong $\\Delta ADC$ vuông tại $D$, ta có:\\\\\n'
        '$\\widehat{ACD} = 90^{\\circ} - \\widehat{CAD} = 90^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\\n'
        'Suy ra thứ tự ba cạnh của $\\Delta ADC$ là: $%s < AC$.\n'
        '\\item Theo nhận xét về tam giác vuông (cạnh huyền là cạnh lớn nhất):\\\\\n'
        'Trong $\\Delta ABC$ vuông tại $B$: $AB < AC$ và $BC < AC$.\\\\\n'
        'Trong $\\Delta ADC$ vuông tại $D$: $AD < AC$ và $CD < AC$.\\\\\n'
        'Cộng vế theo vế bốn bất đẳng thức trên, ta được:\\\\\n'
        '$AB + BC + CD + DA < AC + AC + AC + AC = 4 \\cdot AC$.\\\\\n'
        'Vậy chu vi tứ giác $ABCD$ nhỏ hơn $4 \\cdot AC$ (và ngoài ra $\\widehat{BAD} = %s^{\\circ}$, $\\widehat{BCD} = %s^{\\circ}$).\n'
        '\\end{enumEX}'
        % (alpha, acb, cmp_ab_bc, beta, acd, cmp_ad_dc, bad, bcd)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
