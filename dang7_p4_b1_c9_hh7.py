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

def bt_dang7_p4_b1_c9_hh7(self):
    hb, hc = random.choice([(3, 5), (4, 7), (2, 5), (5, 8)])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (H) at (1.5,0);\n'
        '\\coordinate (D) at (3.0,0);\n'
        '\\coordinate (C) at (5.0,0);\n'
        '\\coordinate (A) at (1.5,3.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (A)--(D);\n'
        '\\draw[line width=1pt] (1.5,0.25)--(1.75,0.25)--(1.75,0);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tam giác nhọn $ABC$ có đường cao $AH$ ($H$ nằm giữa $B$ và $C$), biết $HB = %s\\text{ cm}$ và $HC = %s\\text{ cm}$. Trên tia $HC$ lấy điểm $D$ sao cho $HD = HB$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao điểm $D$ nằm giữa $H$ và $C$. Chứng minh $\\Delta AHB = \\Delta AHD$, từ đó suy ra $AD = AB$ và $\\widehat{ADH} = \\widehat{B}$.\n'
        '\\item Chứng minh $\\widehat{ADC}$ là góc tù, từ đó suy ra $AB < AC$ và $\\widehat{B} > \\widehat{C}$.\n'
        '\\end{enumEX}'
        % (hb, hc, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trên tia $HC$, ta có $HD = HB = %s\\text{ cm} < %s\\text{ cm} = HC$, nên điểm $D$ nằm giữa hai điểm $H$ và $C$.\\\\\n'
        'Xét hai tam giác vuông $\\Delta AHB$ và $\\Delta AHD$ (cùng vuông tại $H$), ta có:\\\\\n'
        '$AH$ là cạnh góc vuông chung;\\\\\n'
        '$HB = HD$ (theo cách dựng).\\\\\n'
        'Suy ra $\\Delta AHB = \\Delta AHD$ (hai cạnh góc vuông).\\\\\n'
        'Do đó $AD = AB$ (hai cạnh tương ứng) và $\\widehat{ADH} = \\widehat{B}$ (hai góc tương ứng).\n'
        '\\item Vì $\\Delta ABC$ nhọn nên $\\widehat{B} < 90^{\\circ}$, suy ra $\\widehat{ADH} = \\widehat{B} < 90^{\\circ}$.\\\\\n'
        'Do $D$ nằm giữa $H$ và $C$ nên $\\widehat{ADH}$ và $\\widehat{ADC}$ là hai góc kề bù, suy ra $\\widehat{ADC} = 180^{\\circ} - \\widehat{ADH} > 90^{\\circ}$, tức $\\widehat{ADC}$ là góc tù.\\\\\n'
        'Trong $\\Delta ADC$ có $\\widehat{ADC}$ là góc tù nên cạnh $AC$ đối diện với góc $D$ là cạnh lớn nhất, suy ra $AC > AD$.\\\\\n'
        'Mà $AD = AB$ nên $AC > AB$ (hay $AB < AC$).\\\\\n'
        'Áp dụng định lí quan hệ giữa góc và cạnh đối diện trong $\\Delta ABC$, từ $AC > AB$ ta suy ra $\\widehat{B} > \\widehat{C}$.\n'
        '\\end{enumEX}'
        % (hb, hc)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
