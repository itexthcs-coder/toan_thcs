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

def bt_dang17_p2_b2_c9_hh7(self):
    h = random.choice([30, 40, 50])
    hm = random.choice([20, 25])
    hn = hm + random.choice([15, 20])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-0.8,0);\n'
        '\\coordinate (R) at (4.6,0);\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (M) at (1.8,0);\n'
        '\\coordinate (N) at (3.6,0);\n'
        '\\coordinate (K) at (-0.3,0);\n'
        '\\coordinate (A) at (0,2.5);\n'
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

    noidungcauhoi = ('Một nông trại ở vị trí $A$ cách một bờ sông thẳng $d$ một khoảng $AH = %s\\text{ m}$ ($AH \\perp d$ tại $H$). Người ta dự kiến đặt máy bơm trên bờ sông tại vị trí $M$ hoặc $N$ nằm về cùng một phía đối với $H$, biết $HM = %s\\text{ m}$ và $HN = %s\\text{ m}$. Xét tính đúng sai của các khẳng định sau: %s'
                     % (h, hm, hn, tikz))

    list_nb_da_1 = [
        '\\True Đường ống ngắn nhất nối từ bờ sông $d$ đến nông trại $A$ có độ dài là $%s\\text{ m}$ (đặt máy bơm tại $H$)' % h,
        'Đường ống ngắn nhất có độ dài nhỏ hơn $%s\\text{ m}$' % h
    ]
    loigiai_nb_1 = ('Vì $AH \\perp d$ nên $AH = %s\\text{ m}$ là đường ngắn nhất trong các đoạn nối từ $A$ đến một điểm trên $d$.' % h)

    list_th_da_1 = [
        '\\True Nếu đặt máy bơm tại $M$ hoặc $N$, độ dài ống nối $AM$ và $AN$ đều lớn hơn $%s\\text{ m}$' % h,
        'Nếu đặt máy bơm tại $M$ thì độ dài ống $AM$ bằng $%s\\text{ m}$' % h
    ]
    loigiai_th_1 = ('Vì $M, N$ đều khác $H$ nên $AM, AN$ là các đường xiên kẻ từ $A$ đến $d$, suy ra $AM > AH = %s\\text{ m}$ và $AN > AH = %s\\text{ m}$.' % (h, h))

    list_vd_da_1 = [
        '\\True Đặt máy bơm tại $M$ cần ít ống dẫn hơn so với đặt tại $N$ (tức là $AM < AN$)',
        'Đặt máy bơm tại $N$ cần ít ống dẫn hơn so với đặt tại $M$ (tức là $AN < AM$)'
    ]
    loigiai_vd_1 = ('Vì $M, N$ cùng phía với $H$ và $HM = %s\\text{ m} < %s\\text{ m} = HN$ nên $M$ nằm giữa $H$ và $N$. Khi đó $\\widehat{AMN}$ là góc tù trong $\\Delta AMN$, suy ra $AM < AN$.' % (hm, hn))

    list_vdc_da_1 = [
        '\\True Một chòi canh $K$ dựng ngay trên bờ sông $d$ có khoảng cách đến đường thẳng $d$ bằng $0\\text{ m}$',
        'Khoảng cách từ chòi canh $K$ trên bờ sông $d$ đến nông trại $A$ bằng $0\\text{ m}$'
    ]
    loigiai_vdc_1 = ('Vì điểm $K$ nằm trên đường thẳng $d$ nên khoảng cách từ $K$ đến $d$ bằng $0\\text{ m}$ (còn khoảng cách từ $K$ đến $A$ là $KA \\ge AH = %s\\text{ m} > 0$).' % h)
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
