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

def bt_dang12_p2_b2_c9_hh7(self):
    a, b, c, e = random.choice([
        (Decimal('3.4'), Decimal('4.2'), Decimal('5.5'), Decimal('7.1')),
        (Decimal('4.1'), Decimal('5.3'), Decimal('6.6'), Decimal('8.2')),
        (Decimal('2.8'), Decimal('3.9'), Decimal('5.1'), Decimal('6.7')),
    ])
    vals = [c, a, e, b]
    random.shuffle(vals)
    avg_bc = (b + c) / Decimal(2)

    noidungcauhoi = ('Từ điểm $A$ nằm ngoài đường thẳng $d$, kẻ đường vuông góc $AH$ ($H \\in d$). Trên một tia gốc $H$ nằm trên $d$, lấy ba điểm $M, N, P$ sao cho $HM < HN < HP$. Biết độ dài bốn đoạn thẳng $AH, AM, AN, AP$ (không theo thứ tự) là $%s\\text{ cm}$; $%s\\text{ cm}$; $%s\\text{ cm}$; $%s\\text{ cm}$. Xét tính đúng sai của các khẳng định sau:'
                     % (fmt_num(vals[0]), fmt_num(vals[1]), fmt_num(vals[2]), fmt_num(vals[3])))

    list_nb_da_1 = [
        '\\True Khoảng cách từ điểm $A$ đến đường thẳng $d$ bằng $%s\\text{ cm}$' % fmt_num(a),
        'Khoảng cách từ điểm $A$ đến đường thẳng $d$ bằng $%s\\text{ cm}$' % fmt_num(b)
    ]
    loigiai_nb_1 = ('Vì đường vuông góc $AH$ ngắn hơn mọi đường xiên nên $AH$ nhận giá trị nhỏ nhất là $%s\\text{ cm}$, tức khoảng cách từ $A$ đến $d$ bằng $%s\\text{ cm}$.' % (fmt_num(a), fmt_num(a)))

    list_th_da_1 = [
        '\\True Độ dài $AM = %s\\text{ cm}$, $AN = %s\\text{ cm}$ và $AP = %s\\text{ cm}$' % (fmt_num(b), fmt_num(c), fmt_num(e)),
        'Độ dài $AM = %s\\text{ cm}$ và $AP = %s\\text{ cm}$' % (fmt_num(e), fmt_num(b))
    ]
    loigiai_th_1 = ('Vì $HM < HN < HP$ trên cùng một tia gốc $H$ nên $AH < AM < AN < AP$. Đối chiếu với $%s < %s < %s < %s$, ta có $AM = %s\\text{ cm}$, $AN = %s\\text{ cm}$, $AP = %s\\text{ cm}$.' % (fmt_num(a), fmt_num(b), fmt_num(c), fmt_num(e), fmt_num(b), fmt_num(c), fmt_num(e)))

    list_vd_da_1 = [
        '\\True Trong $\\Delta ANP$, góc $\\widehat{ANP}$ là góc tù',
        'Trong $\\Delta ANP$, góc $\\widehat{ANP}$ là góc nhọn'
    ]
    loigiai_vd_1 = ('Trong $\\Delta AHN$ vuông tại $H$, góc $\\widehat{ANH}$ là góc nhọn. Vì $N$ nằm giữa $H$ và $P$ nên $\\widehat{ANP}$ kề bù với $\\widehat{ANH}$, do đó $\\widehat{ANP}$ là góc tù.')

    list_vdc_da_1 = [
        '\\True Giá trị trung bình $\\dfrac{AM + AN}{2} = %s\\text{ cm}$ lớn hơn $AH$' % fmt_num(avg_bc),
        'Hiệu $AP - AM$ nhỏ hơn $%s\\text{ cm}$' % fmt_num(e - b)
    ]
    loigiai_vdc_1 = ('Ta có $\\dfrac{AM + AN}{2} = \\dfrac{%s + %s}{2} = %s\\text{ cm} > %s\\text{ cm} = AH$, còn $AP - AM = %s - %s = %s\\text{ cm}$.' % (fmt_num(b), fmt_num(c), fmt_num(avg_bc), fmt_num(a), fmt_num(e), fmt_num(b), fmt_num(e - b)))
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
