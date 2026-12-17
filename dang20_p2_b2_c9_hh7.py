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

def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang20_p2_b2_c9_hh7(self):
    bc_m = random.choice([10, 12, 14])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (4.0,0);\n'
        '\\coordinate (C) at (0,3.0);\n'
        '\\coordinate (M) at (2.1,0);\n'
        '\\coordinate (N) at (0,1.6);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(N);\n'
        '\\draw[line width=1pt, dashed] (N)--(B);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above left] {$C$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (N) circle (1pt) node[left] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Một góc sân chơi có dạng tam giác vuông $ABC$ vuông tại $A$ với cạnh $BC = %s\\text{ m}$. Các em học sinh đặt một chốt $M$ trên cạnh $AB$ và một chốt $N$ trên cạnh $AC$ ($M, N$ không trùng các đỉnh) rồi căng dây trang trí nối từ $M$ đến $N$. Xét tính đúng sai của các khẳng định sau: %s' % (bc_m, tikz))

    list_nb_da_1 = [
        '\\True Khoảng cách từ góc $B$ đến cạnh tường $AC$ bằng chiều dài cạnh $AB$',
        'Khoảng cách từ góc $B$ đến cạnh tường $AC$ bằng chiều dài cạnh $BC = %s\\text{ m}$' % bc_m
    ]
    loigiai_nb_1 = ('Vì $BA \\perp AC$ tại $A$ nên khoảng cách từ điểm $B$ đến đường thẳng $AC$ bằng $AB$.')

    list_th_da_1 = [
        '\\True Đoạn dây $MN$ luôn ngắn hơn khoảng cách từ chốt $N$ đến góc $B$ (tức $MN < NB$)',
        'Đoạn dây $MN$ luôn dài hơn đoạn nối $NB$ (tức $MN > NB$)'
    ]
    loigiai_th_1 = ('Trong $\\Delta AMN$ vuông tại $A$, góc $\\widehat{AMN}$ là góc nhọn, suy ra góc kề bù $\\widehat{NMB}$ là góc tù. Do đó trong $\\Delta NMB$ có $MN < NB$.')

    list_vd_da_1 = [
        '\\True Đoạn dây $MN$ luôn ngắn hơn $%s\\text{ m}$' % bc_m,
        'Đoạn dây $MN$ có thể dài bằng $%s\\text{ m}$' % bc_m
    ]
    loigiai_vd_1 = ('Trong $\\Delta ABN$ vuông tại $A$ có $\\widehat{ANB}$ nhọn suy ra góc kề bù $\\widehat{BNC}$ tù, nên trong $\\Delta BNC$ có $NB < BC = %s\\text{ m}$. Vì $MN < NB$ nên $MN < %s\\text{ m}$.' % (bc_m, bc_m))

    list_vdc_da_1 = [
        '\\True Nếu dùng sợi dây dài đúng $%s\\text{ m}$, các em luôn căng đủ từ $M$ đến $N$ (với $MN < %s\\text{ m}$)' % (bc_m, bc_m),
        'Nếu dùng sợi dây dài đúng $%s\\text{ m}$, dây sẽ không đủ nối từ $N$ đến góc $B$' % bc_m
    ]
    loigiai_vdc_1 = ('Vì $MN < NB < BC = %s\\text{ m}$ nên sợi dây dài $%s\\text{ m}$ luôn dài hơn cả $MN$ và $NB$, đủ để căng từ $M$ tới $N$ (và cả từ $N$ tới $B$).' % (bc_m, bc_m))
    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip(answers, [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers[0]) + '}\n'
               '{' + str(shuffled_answers[1]) + '}\n'
               '{' + str(shuffled_answers[2]) + '}\n'
               '{' + str(shuffled_answers[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions[0]) + '\n'
               '\\item ' + str(shuffled_solutions[1]) + '\n'
               '\\item ' + str(shuffled_solutions[2]) + '\n'
               '\\item ' + str(shuffled_solutions[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
