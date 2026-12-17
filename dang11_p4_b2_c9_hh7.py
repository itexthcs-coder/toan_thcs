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

def bt_dang11_p4_b2_c9_hh7(self):
    hb, hm = random.choice([(2, 3), (2, 4), (3, 4), (3, 5)])
    mb = hb + hm
    hc = hm + mb

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (H) at (1.3,0);\n'
        '\\coordinate (M) at (2.8,0);\n'
        '\\coordinate (C) at (5.6,0);\n'
        '\\coordinate (A) at (1.3,2.8);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (A)--(M);\n'
        '\\draw[line width=1pt] (1.55,0)--(1.55,0.25)--(1.3,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tam giác nhọn $ABC$ có đường cao $AH$ và đường trung tuyến $AM$ ($H, M$ thuộc cạnh $BC$). Biết điểm $H$ nằm giữa $B$ và $M$ sao cho $HB = %s\\text{ cm}$ và $HM = %s\\text{ cm}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài $HC$ và chứng minh $HB < HM < HC$.\n'
        '\\item Chứng minh $AH < AB < AM < AC$, từ đó suy ra $\\widehat{C} < \\widehat{B}$.\n'
        '\\end{enumEX}'
        % (hb, hm, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $H$ nằm giữa $B$ và $M$ nên $MB = HB + HM = %s + %s = %s\\text{ cm}$.\\\\\n'
        'Vì $M$ là trung điểm của $BC$ nên $MC = MB = %s\\text{ cm}$, và $M$ nằm giữa $H, C$ nên $HC = HM + MC = %s + %s = %s\\text{ cm}$.\\\\\n'
        'Vì $%s < %s < %s$ nên $HB < HM < HC$.\n'
        '\\item Trong $\\Delta AHB$ vuông tại $H$, $AH < AB$ và góc $\\widehat{ABH}$ nhọn.\\\\\n'
        'Lấy điểm $D$ trên tia $HM$ sao cho $HD = HB = %s\\text{ cm}$. Khi đó $\\Delta AHB = \\Delta AHD$ (c.g.c) $\\Rightarrow AD = AB$ và $\\widehat{ADH} = \\widehat{ABH} < 90^{\\circ}$.\\\\\n'
        'Vì $HD = %s\\text{ cm} < %s\\text{ cm} = HM$ nên $D$ nằm giữa $H$ và $M$, suy ra $\\widehat{ADM}$ tù $\\Rightarrow AD < AM$, hay $AB < AM$.\\\\\n'
        'Tương tự, trong $\\Delta AHM$ vuông tại $H$, $\\widehat{AMH}$ nhọn suy ra $\\widehat{AMC}$ tù, nên trong $\\Delta AMC$ có $AM < AC$.\\\\\n'
        'Vậy $AH < AB < AM < AC$. Áp dụng định lí quan hệ góc và cạnh đối diện trong $\\Delta ABC$, từ $AB < AC$ ta suy ra $\\widehat{C} < \\widehat{B}$.\n'
        '\\end{enumEX}'
        % (hb, hm, mb, mb, hm, mb, hc, hb, hm, hc, hb, hb, hm)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
