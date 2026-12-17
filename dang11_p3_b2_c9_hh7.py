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

def bt_dang11_p3_b2_c9_hh7(self):
    # Dạng 11: Tìm số đo góc ANH khi biết góc nhọn AMH và góc MAN trong mô hình H-M-N thẳng hàng
    amh = random.choice([58, 64, 72, 76])
    man = random.choice([18, 22, 26])
    anh = amh - man
    kq_str = str(anh)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-0.6,0);\n'
        '\\coordinate (R) at (4.4,0);\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (M) at (1.6,0);\n'
        '\\coordinate (N) at (3.6,0);\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\draw[line width=1pt] (L)--(R) (A)--(H) (A)--(M) (A)--(N);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (N) circle (1pt) node[below] {$N$};\n'
        '\\node[above right] at (R) {$d$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Từ điểm $A$ nằm ngoài đường thẳng $d$, kẻ đường vuông góc $AH$ ($H \\in d$). Trên một tia gốc $H$ nằm trên $d$, lấy hai điểm $M, N$ với $M$ nằm giữa $H$ và $N$. Biết $\\widehat{AMH} = %s^{\\circ}$ và $\\widehat{MAN} = %s^{\\circ}$. Tính số đo góc $\\widehat{ANH}$ (theo đơn vị độ). %s'
                     % (amh, man, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Vì $M$ nằm giữa $H$ và $N$ nên $\\widehat{AMH}$ là góc ngoài tại đỉnh $M$ của $\\Delta AMN$.\\\\\n'
               'Áp dụng định lí góc ngoài của tam giác, ta có $\\widehat{AMH} = \\widehat{MAN} + \\widehat{ANH}$.\\\\\n'
               'Suy ra $\\widehat{ANH} = %s^{\\circ} - %s^{\\circ} = %s^{\\circ}$.'
               % (amh, man, anh))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
