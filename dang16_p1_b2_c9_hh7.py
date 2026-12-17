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

def bt_dang16_p1_b2_c9_hh7(self):
    # Dạng 16: Tam giác cân ABC với M di động giữa B và C (Bài 9.8 SGK)
    a = random.choice([5, 6, 7, Decimal('6.5')])
    mode = random.choice(['min_pos', 'possible_val'])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.0,0);\n'
        '\\coordinate (A) at (2.0,2.8);\n'
        '\\coordinate (M) at (1.3,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(M);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    if mode == 'min_pos':
        noidungcauhoi = ('Cho tam giác $ABC$ cân tại $A$ ($AB = AC = %s\\text{ cm}$). Lấy điểm $M$ nằm giữa $B$ và $C$. Độ dài đoạn thẳng $AM$ nhỏ nhất khi $M$ ở vị trí nào trên $BC$? %s' % (fmt_num(a), tikz))
        da = '$M$ là chân đường vuông góc hạ từ $A$ xuống $BC$'
        distractors = [
            '$M$ trùng với một điểm bất kì gần $B$ hơn $C$',
            '$M$ chia $BC$ theo tỉ số $1 : 2$',
            '$M$ không thể tạo ra giá trị nhỏ nhất cho $AM$'
        ]
        loigiai = ('Khi $M$ thay đổi trên đoạn $BC$, đoạn $AM$ nhỏ nhất khi $AM$ là đường vuông góc hạ từ $A$ xuống đường thẳng $BC$, tức là $M$ là chân đường vuông góc hạ từ $A$ xuống $BC$.')
    else:
        bad_val = a + Decimal('0.5')
        noidungcauhoi = ('Cho tam giác $ABC$ cân tại $A$ có $AB = AC = %s\\text{ cm}$. Lấy điểm $M$ tùy ý nằm giữa $B$ và $C$. Độ dài đoạn thẳng $AM$ \\textbf{không thể} bằng giá trị nào dưới đây? %s' % (fmt_num(a), tikz))
        da = '$%s\\text{ cm}$' % fmt_num(bad_val)
        distractors = [
            '$%s\\text{ cm}$' % fmt_num(a - Decimal('1.2')),
            '$%s\\text{ cm}$' % fmt_num(a - Decimal('2.1')),
            '$%s\\text{ cm}$' % fmt_num(a - Decimal('0.5'))
        ]
        loigiai = ('Gọi $AH$ là đường vuông góc hạ từ $A$ xuống $BC$. Nếu $M \\equiv H$ thì $AM = AH < AB$; nếu $M \\neq H$, vì $M$ nằm giữa $B$ và $C$ nên một trong hai góc $\\widehat{AMB}, \\widehat{AMC}$ là góc tù hoặc góc vuông (chẳng hạn $\\widehat{AMB} \\ge 90^{\\circ}$), suy ra $AM < AB = %s\\text{ cm}$. Do đó $AM$ không thể bằng $%s\\text{ cm}$.' % (fmt_num(a), fmt_num(bad_val)))

    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
