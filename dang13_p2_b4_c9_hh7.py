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

def bt_dang13_p2_b4_c9_hh7(self):
    noidungcauhoi = ('Xét tính đúng sai của các phát biểu tổng quát sau về sự đồng quy của các đường trong một tam giác:')

    list_nb_da_1 = [
        '\\True Ba đường trung tuyến của một tam giác luôn đồng quy tại một điểm nằm bên trong tam giác đó',
        'Trong tam giác tù, trọng tâm có thể nằm bên ngoài tam giác'
    ]
    loigiai_nb_1 = ('Vì mỗi đường trung tuyến nằm hoàn toàn bên trong tam giác (trừ hai đầu mút) nên giao điểm của ba đường trung tuyến luôn nằm bên trong tam giác.')

    list_th_da_1 = [
        '\\True Ba đường phân giác của một tam giác luôn đồng quy tại một điểm cách đều ba cạnh của tam giác đó',
        'Giao điểm của ba đường phân giác luôn cách đều ba đỉnh của mọi tam giác'
    ]
    loigiai_th_1 = ('Theo Định lí 2, giao điểm ba đường phân giác cách đều ba cạnh của tam giác (chỉ cách đều ba đỉnh trong tam giác đều).')

    list_vd_da_1 = [
        '\\True Nếu hai đường trung tuyến của một tam giác bằng nhau thì tam giác đó là tam giác cân',
        'Trong mọi tam giác, ba đường trung tuyến luôn có độ dài bằng nhau'
    ]
    loigiai_vd_1 = ('Theo Bài 9.21b SGK, nếu tam giác có hai đường trung tuyến bằng nhau thì tam giác đó cân; chỉ tam giác đều mới có cả ba trung tuyến bằng nhau.')

    list_vdc_da_1 = [
        '\\True Trong tam giác cân tại $A$, điểm đồng quy của ba đường phân giác nằm trên đường trung tuyến xuất phát từ $A$',
        'Trong mọi tam giác không cân, trọng tâm luôn trùng với giao điểm ba đường phân giác'
    ]
    loigiai_vdc_1 = ('Theo Ví dụ 2 SGK, trong tam giác cân tại $A$, giao điểm ba đường phân giác nằm trên đường trung tuyến ứng với cạnh đáy $BC$.')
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
