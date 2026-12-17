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

def bt_dang14_p2_b3_c9_hh7(self):
    ab, ac, bc = random.choice([(6, 8, 10), (5, 7, 9), (7, 9, 11)])
    low = bc
    high = ab + ac
    cnt_int = high - low - 1

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\coordinate (A) at (1.7,2.7);\n'
        '\\coordinate (E) at (2.0,1.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (E)--(B) (E)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (E) circle (1pt) node[above] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$ và $BC = %s\\text{ cm}$. Lấy điểm $E$ nằm bên trong $\\Delta ABC$. Xét tính đúng sai của các khẳng định sau: %s' % (ab, ac, bc, tikz))

    list_nb_da_1 = [
        '\\True Trong $\\Delta EBC$, ta có $EB + EC > %s\\text{ cm}$' % bc,
        'Trong $\\Delta EBC$, ta có $EB + EC < %s\\text{ cm}$' % bc
    ]
    loigiai_nb_1 = ('Áp dụng bất đẳng thức tam giác cho $\\Delta EBC$: $EB + EC > BC = %s\\text{ cm}$.' % bc)

    list_th_da_1 = [
        '\\True Theo kết quả Bài 9.12 SGK, ta có $EB + EC < AB + AC = %s\\text{ cm}$' % high,
        'Ta có $EB + EC > AB + AC = %s\\text{ cm}$' % high
    ]
    loigiai_th_1 = ('Áp dụng Bài 9.12 SGK (kéo dài $AE$ cắt $BC$ tại $N$), ta có $EB + EC < AB + AC = %s + %s = %s\\text{ cm}$.' % (ab, ac, high))

    list_vd_da_1 = [
        '\\True Tổng $EB + EC$ thỏa mãn bất đẳng thức kép $%s < EB + EC < %s$' % (low, high),
        'Có thể chọn điểm $E$ bên trong tam giác sao cho $EB + EC = %s\\text{ cm}$' % high
    ]
    loigiai_vd_1 = ('Kết hợp $EB + EC > %s$ và $EB + EC < %s$, ta được $%s < EB + EC < %s$.' % (low, high, low, high))

    list_vdc_da_1 = [
        '\\True Nếu $EB + EC$ (theo $\\text{cm}$) là một số nguyên thì có $%s$ giá trị có thể có' % cnt_int,
        'Nếu $EB + EC$ là một số nguyên thì chỉ có $1$ giá trị có thể có'
    ]
    loigiai_vdc_1 = ('Vì $%s < EB + EC < %s$ và $EB + EC \\in \\mathbb{Z}$ nên có $%s$ giá trị nguyên là $\\{%s; \\dots; %s\\}$.' % (low, high, cnt_int, low + 1, high - 1))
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
