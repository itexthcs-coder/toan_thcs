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

def bt_dang4_p4_b2_c9_hh7(self):
    a = random.choice([6, 8, 9, 10])
    h = a - random.choice([2, 3])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (M) at (1.2,0);\n'
        '\\coordinate (H) at (2.0,0);\n'
        '\\coordinate (C) at (4.0,0);\n'
        '\\coordinate (N) at (5.4,0);\n'
        '\\coordinate (A) at (2.0,2.8);\n'
        '\\draw[line width=1pt] (A)--(B)--(N) (A)--(C) (A)--(H) (A)--(M) (A)--(N);\n'
        '\\draw[line width=1pt] (2.25,0)--(2.25,0.25)--(2,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\fill (N) circle (1pt) node[below right] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tam giác $ABC$ cân tại $A$ có $AB = AC = %s\\text{ cm}$ và đường cao $AH = %s\\text{ cm}$ ($H$ nằm giữa $B$ và $C$). Lấy điểm $M$ tùy ý nằm giữa $B$ và $C$, và lấy điểm $N$ nằm trên tia đối của tia $CB$ ($N \\neq C$). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi $M$ thay đổi trên đoạn $BC$, xác định vị trí của $M$ để $AM$ nhỏ nhất và nêu giá trị nhỏ nhất đó.\n'
        '\\item Chứng minh rằng với mọi điểm $M$ nằm giữa $B$ và $C$ thì $AM < AB$, còn đối với điểm $N$ thì $AN > AC$.\n'
        '\\end{enumEX}'
        % (a, h, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $AH \\perp BC$ tại $H$, nên trong các đường nối từ $A$ đến đường thẳng $BC$, đường vuông góc $AH$ là đường ngắn nhất. Do đó $AM$ nhỏ nhất khi $M$ trùng với chân đường vuông góc $H$, khi đó giá trị nhỏ nhất là $AM = AH = %s\\text{ cm}$.\n'
        '\\item Xét trường hợp điểm $M$ nằm giữa $B$ và $C$:\\\\\n'
        '- Nếu $M \\equiv H$, trong $\\Delta AHB$ vuông tại $H$ có $AM = AH < AB$.\\\\\n'
        '- Nếu $M \\neq H$, chẳng hạn $M$ nằm giữa $B$ và $H$ (tương tự nếu $M$ nằm giữa $H$ và $C$): trong $\\Delta AHM$ vuông tại $H$, $\\widehat{AMH}$ là góc nhọn nên góc kề bù $\\widehat{AMB}$ là góc tù, suy ra trong $\\Delta AMB$ có $AM < AB$.\\\\\n'
        'Vậy với mọi điểm $M$ nằm giữa $B$ và $C$ ta luôn có $AM < AB = %s\\text{ cm}$.\\\\\n'
        'Xét điểm $N$ trên tia đối của tia $CB$: vì $\\Delta ABC$ cân tại $A$ nên $\\widehat{ACB}$ là góc nhọn, suy ra góc kề bù $\\widehat{ACN}$ là góc tù. Trong $\\Delta ACN$ tù tại $C$, cạnh $AN$ đối diện góc tù là cạnh lớn nhất nên $AN > AC$.\n'
        '\\end{enumEX}'
        % (h, a)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
