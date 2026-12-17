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

def bt_dang2_p4_b2_c9_hh7(self):
    hm, hn = random.choice([(3, 5), (4, 7), (Decimal('2.5'), Decimal('4.5'))])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-2.4,0);\n'
        '\\coordinate (R) at (4.2,0);\n'
        '\\coordinate (P) at (-1.5,0);\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (M) at (1.5,0);\n'
        '\\coordinate (N) at (3.4,0);\n'
        '\\coordinate (A) at (0,2.5);\n'
        '\\draw[line width=1pt] (L)--(R) (A)--(P) (A)--(H) (A)--(M) (A)--(N);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (P) circle (1pt) node[below] {$P$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (N) circle (1pt) node[below] {$N$};\n'
        '\\node[above right] at (R) {$d$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Từ điểm $A$ nằm ngoài đường thẳng $d$, kẻ đường vuông góc $AH$ ($H \\in d$). Trên một tia gốc $H$ nằm trên $d$, lấy hai điểm $M, N$ sao cho $HM = %s\\text{ cm}$ và $HN = %s\\text{ cm}$. Trên tia đối của tia $HM$, lấy điểm $P$ sao cho $HP = HM$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh $M$ nằm giữa $H$ và $N$, từ đó chứng minh góc $\\widehat{AMN}$ là góc tù và suy ra $AM < AN$.\n'
        '\\item Chứng minh $AP = AM$, từ đó so sánh $AP$ và $AN$.\n'
        '\\end{enumEX}'
        % (fmt_num(hm), fmt_num(hn), tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trên cùng một tia gốc $H$, vì $HM = %s\\text{ cm} < %s\\text{ cm} = HN$ nên điểm $M$ nằm giữa hai điểm $H$ và $N$.\\\\\n'
        'Trong $\\Delta AHM$ vuông tại $H$, góc $\\widehat{AMH}$ là góc nhọn. Vì $M$ nằm giữa $H$ và $N$ nên $\\widehat{AMH}$ và $\\widehat{AMN}$ là hai góc kề bù, suy ra $\\widehat{AMN} = 180^{\\circ} - \\widehat{AMH} > 90^{\\circ}$ (góc tù).\\\\\n'
        'Trong $\\Delta AMN$ có $\\widehat{AMN}$ là góc tù nên cạnh $AN$ đối diện góc tù là cạnh lớn nhất, suy ra $AM < AN$.\n'
        '\\item Xét hai tam giác vuông $\\Delta AHP$ và $\\Delta AHM$ (vuông tại $H$) có $AH$ chung và $HP = HM$, suy ra $\\Delta AHP = \\Delta AHM$ (hai cạnh góc vuông).\\\\\n'
        'Do đó $AP = AM$ (hai cạnh tương ứng). Kết hợp với câu a) suy ra $AP < AN$.\n'
        '\\end{enumEX}'
        % (fmt_num(hm), fmt_num(hn))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
