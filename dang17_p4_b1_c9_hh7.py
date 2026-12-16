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

def bt_dang17_p4_b1_c9_hh7(self):
    kind = random.choice(['obtuse', 'sharp'])
    if kind == 'obtuse':
        ang_A = random.choice([108, 116, 124, 132])
        ang_BC = (180 - ang_A) // 2
        keo = random.choice([Decimal('3.5'), Decimal('4.2'), Decimal('4.8')])
        diff = random.choice([Decimal('1.4'), Decimal('1.8')])
        xa = keo + diff
        P = 2 * keo + xa
        cmp_txt = 'xà ngang $BC$ dài hơn thanh kèo $AB, AC$ ($BC > AB = AC$)'
        eq_word = 'xà ngang dài hơn thanh kèo là $%s\\text{ m}$' % fmt_num(diff)
        solve_lines = (
            'Gọi độ dài thanh kèo là $AB = AC = x\\text{ (m)}$ ($x > 0$). Vì $BC > AB$ và hiệu độ dài là $%s\\text{ m}$ nên chiều dài xà ngang là $BC = x + %s\\text{ (m)}$.\\\\\n'
            'Chu vi khung kèo là $2x + (x + %s) = %s \\Leftrightarrow 3x = %s \\Leftrightarrow x = %s\\text{ (m)}$.\\\\\n'
            'Vậy hai thanh kèo $AB = AC = %s\\text{ m}$ và xà ngang $BC = %s + %s = %s\\text{ m}$.'
            % (fmt_num(diff), fmt_num(diff), fmt_num(diff), fmt_num(P), fmt_num(P - diff), fmt_num(keo),
               fmt_num(keo), fmt_num(keo), fmt_num(diff), fmt_num(xa))
        )
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (5.6,0);\n'
            '\\coordinate (A) at (2.8,1.5);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
    else:
        ang_A = random.choice([44, 52])
        ang_BC = (180 - ang_A) // 2
        xa = random.choice([Decimal('2.4'), Decimal('3.2')])
        diff = random.choice([Decimal('0.8'), Decimal('1.2')])
        keo = xa + diff
        P = 2 * keo + xa
        cmp_txt = 'thanh kèo $AB, AC$ dài hơn xà ngang $BC$ ($AB = AC > BC$)'
        eq_word = 'thanh kèo dài hơn xà ngang là $%s\\text{ m}$' % fmt_num(diff)
        solve_lines = (
            'Gọi độ dài xà ngang là $BC = x\\text{ (m)}$ ($x > 0$). Vì $AB > BC$ và hiệu độ dài là $%s\\text{ m}$ nên mỗi thanh kèo dài $AB = AC = x + %s\\text{ (m)}$.\\\\\n'
            'Chu vi khung kèo là $2(x + %s) + x = %s \\Leftrightarrow 3x + %s = %s \\Leftrightarrow 3x = %s \\Leftrightarrow x = %s\\text{ (m)}$.\\\\\n'
            'Vậy xà ngang $BC = %s\\text{ m}$ và mỗi thanh kèo $AB = AC = %s + %s = %s\\text{ m}$.'
            % (fmt_num(diff), fmt_num(diff), fmt_num(diff), fmt_num(P), fmt_num(2 * diff), fmt_num(P), fmt_num(P - 2 * diff), fmt_num(xa),
               fmt_num(xa), fmt_num(xa), fmt_num(diff), fmt_num(keo))
        )
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (3.0,0);\n'
            '\\coordinate (A) at (1.5,3.1);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

    noidungcauhoi = (
        'Một vì kèo mái nhà có dạng $\\Delta ABC$ cân tại $A$, trong đó $BC$ là xà ngang, còn $AB$ và $AC$ là hai thanh kèo xiên. Biết góc ở đỉnh mái $\\widehat{A} = %s^{\\circ}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo góc nghiêng $\\widehat{B}, \\widehat{C}$ của thanh kèo so với xà ngang và cho biết giữa thanh kèo với xà ngang $BC$, thanh nào dài hơn? Vì sao?\n'
        '\\item Biết tổng chiều dài cả ba thanh (chu vi tam giác $ABC$) là $%s\\text{ m}$ và %s. Tính độ dài mỗi thanh của vì kèo.\n'
        '\\end{enumEX}'
        % (ang_A, tikz, fmt_num(P), eq_word)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $\\Delta ABC$ cân tại $A$ nên hai góc nghiêng ở đáy bằng nhau:\\\\\n'
        '$\\widehat{B} = \\widehat{C} = \\dfrac{180^{\\circ} - %s^{\\circ}}{2} = %s^{\\circ}$.\\\\\n'
        'So sánh $\\widehat{A} = %s^{\\circ}$ với $\\widehat{B} = \\widehat{C} = %s^{\\circ}$, theo định lí quan hệ giữa góc và cạnh đối diện, ta kết luận %s.\n'
        '\\item %s\n'
        '\\end{enumEX}'
        % (ang_A, ang_BC, ang_A, ang_BC, cmp_txt, solve_lines)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
