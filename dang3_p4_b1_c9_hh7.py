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

def bt_dang3_p4_b1_c9_hh7(self):
    ang_B = random.choice([32, 36, 40])
    ang_ACD = random.choice([22, 26, 30])
    ang_BDC = 90 + ang_ACD
    ang_BCD = 180 - ang_B - ang_BDC

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (0,3.2);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\coordinate (D) at (0,1.6);\n'
        '\\coordinate (E) at (2.2,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (D)--(C) (D)--(E);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[left] {$D$};\n'
        '\\fill (E) circle (1pt) node[below] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tam giác $ABC$ vuông tại $A$ có $\\widehat{B} = %s^{\\circ}$. Lấy điểm $D$ nằm giữa $A$ và $B$, điểm $E$ nằm giữa $A$ và $C$ sao cho $\\widehat{ACD} = %s^{\\circ}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo $\\widehat{BDC}$ và $\\widehat{BCD}$.\n'
        '\\item Chứng minh $DE < DC < BC$.\n'
        '\\end{enumEX}'
        % (ang_B, ang_ACD, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $\\widehat{BDC}$ là góc ngoài tại đỉnh $D$ của $\\Delta ADC$ vuông tại $A$ nên:\\\\\n'
        '$\\widehat{BDC} = \\widehat{DAC} + \\widehat{ACD} = 90^{\\circ} + %s^{\\circ} = %s^{\\circ}$.\\\\\n'
        'Xét $\\Delta BDC$ có $\\widehat{B} = %s^{\\circ}$ và $\\widehat{BDC} = %s^{\\circ}$, suy ra:\\\\\n'
        '$\\widehat{BCD} = 180^{\\circ} - (%s^{\\circ} + %s^{\\circ}) = %s^{\\circ}$.\n'
        '\\item Xét $\\Delta DEC$, góc $\\widehat{DEC}$ là góc ngoài tại đỉnh $E$ của $\\Delta ADE$ vuông tại $A$, nên $\\widehat{DEC} = \\widehat{DAE} + \\widehat{ADE} = 90^{\\circ} + \\widehat{ADE} > 90^{\\circ}$.\\\\\n'
        'Do $\\widehat{DEC}$ là góc tù nên trong $\\Delta DEC$, cạnh $DC$ đối diện với $\\widehat{DEC}$ là cạnh lớn nhất, suy ra $DE < DC$ $(1)$.\\\\\n'
        'Tương tự, trong $\\Delta BDC$ có $\\widehat{BDC} = %s^{\\circ} > 90^{\\circ}$ là góc tù, nên cạnh $BC$ đối diện với $\\widehat{BDC}$ là cạnh lớn nhất, suy ra $DC < BC$ $(2)$.\\\\\n'
        'Từ $(1)$ và $(2)$ suy ra $DE < DC < BC$.\n'
        '\\end{enumEX}'
        % (ang_ACD, ang_BDC, ang_B, ang_BDC, ang_B, ang_BDC, ang_BCD, ang_BDC)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
