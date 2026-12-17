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

def bt_dang18_p2_b3_c9_hh7(self):
    ab, bc, ac = random.choice([(12, 16, 20), (10, 14, 18), (14, 18, 22)])
    P = ab + bc + ac
    half_P = P // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\coordinate (B) at (1.6,2.7);\n'
        '\\coordinate (M) at (2.0,1.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(A) (M)--(B) (M)--(C);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Khoảng cách đường chim bay giữa ba thị trấn $A, B, C$ lần lượt là $AB = %s\\text{ km}$, $BC = %s\\text{ km}$ và $AC = %s\\text{ km}$. Một bưu cục đặt tại vị trí $M$ nằm bên trong vùng tam giác $ABC$. Xét tính đúng sai của các khẳng định sau: %s' % (ab, bc, ac, tikz))

    list_nb_da_1 = [
        '\\True Nếu đi đường vòng từ $A$ qua $B$ rồi tới $C$ thì quãng đường là $%s\\text{ km}$, dài hơn đi thẳng $AC = %s\\text{ km}$' % (ab + bc, ac),
        'Đi vòng từ $A$ qua $B$ tới $C$ ngắn hơn đi thẳng từ $A$ tới $C$'
    ]
    loigiai_nb_1 = ('Quãng đường $AB + BC = %s + %s = %s\\text{ km} > %s\\text{ km} = AC$.' % (ab, bc, ab + bc, ac))

    list_th_da_1 = [
        '\\True Tổng khoảng cách từ bưu cục $M$ đến hai thị trấn $A, B$ luôn nhỏ hơn $%s\\text{ km}$' % (bc + ac),
        'Tổng khoảng cách $MA + MB$ luôn lớn hơn $CA + CB = %s\\text{ km}$' % (bc + ac)
    ]
    loigiai_th_1 = ('Theo Bài 9.12 SGK, vì $M$ nằm bên trong $\\Delta ABC$ nên $MA + MB < CA + CB = %s + %s = %s\\text{ km}$.' % (ac, bc, ac + bc))

    list_vd_da_1 = [
        '\\True Tổng khoảng cách từ bưu cục $M$ đến cả ba thị trấn ($MA + MB + MC$) luôn lớn hơn $%s\\text{ km}$' % half_P,
        'Tổng khoảng cách $MA + MB + MC$ luôn nhỏ hơn $%s\\text{ km}$' % half_P
    ]
    loigiai_vd_1 = ('Ta có $MA + MB > AB$, $MB + MC > BC$, $MC + MA > CA$. Cộng ba vế rồi chia cho $2$ suy ra $MA + MB + MC > \\dfrac{%s}{2} = %s\\text{ km}$.' % (P, half_P))

    list_vdc_da_1 = [
        '\\True Tổng khoảng cách $MA + MB + MC$ luôn nhỏ hơn $%s\\text{ km}$' % P,
        'Có vị trí của $M$ sao cho $MA + MB + MC = %s\\text{ km}$' % P
    ]
    loigiai_vdc_1 = ('Từ $MA + MB < CA + CB$, $MB + MC < AB + AC$, $MC + MA < BC + BA$, cộng ba vế và chia cho $2$ thu được $MA + MB + MC < %s\\text{ km}$.' % P)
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
