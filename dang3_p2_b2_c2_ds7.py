import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

def fmt_dec(val, digits=None):
    if digits is not None:
        d = Decimal(str(val)).quantize(Decimal(digits), rounding=ROUND_HALF_UP)
        s = format(d, 'f')
    else:
        s = str(val)
    return s.replace('.', ',')

def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang3_p2_b2_c2_ds7(self):
    # Dạng 3: Tính căn bậc hai số học của phân số và số thập phân chính phương
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        p, q = random.choice([(7, 12), (5, 11), (8, 13), (9, 14), (6, 17), (11, 15)])
        
        d_base = random.choice([2, 3, 4, 5, 6, 7, 8, 9])
        d_sq = fmt_dec(Decimal(str(d_base))**2 / Decimal('100'))
        d_ans = fmt_dec(Decimal(str(d_base)) / Decimal('10'))
        d_wrong = fmt_dec(Decimal(str(d_base)) / Decimal('100'))
        
        hs_whole, hs_num, hs_den, hs_top, hs_bot = random.choice([
            (1, 9, 16, 5, 4),
            (1, 11, 25, 6, 5),
            (2, 1, 4, 3, 2),
            (1, 24, 25, 7, 5),
            (2, 14, 25, 8, 5)
        ])
        hs_dec = fmt_dec(Decimal(str(hs_top)) / Decimal(str(hs_bot)))
        
        c1_base = random.choice([2, 3, 4, 5])
        c1_in = fmt_dec(Decimal(str(c1_base))**2 / Decimal('10000'))
        c1_out = Decimal(str(c1_base)) / Decimal('100')
        
        c2_bot = random.choice([2, 4, 5, 10])
        c2_out = Decimal('1') / Decimal(str(c2_bot))
        tong_dung = fmt_dec(c1_out + c2_out)
        tong_sai = fmt_dec(c1_out * Decimal('10') + c2_out)
        
        noidungcauhoi = 'Xét giá trị của các biểu thức chứa căn bậc hai số học dưới đây. Khẳng định nào đúng, khẳng định nào sai?'
        
        nb_da_1_d = '\\True $\\sqrt{\\dfrac{%s}{%s}} = \\dfrac{%s}{%s}$' % (p*p, q*q, p, q)
        nb_da_1_s = '$\\sqrt{\\dfrac{%s}{%s}} = \\dfrac{%s}{%s}$' % (p*p, q*q, q, p)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Vì $\\left(\\dfrac{%s}{%s}\\right)^2 = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} > 0$ nên $\\sqrt{\\dfrac{%s}{%s}} = \\dfrac{%s}{%s}$.' % (p, q, p*p, q*q, p, q, p*p, q*q, p, q)
        
        th_da_1_d = '\\True $\\sqrt{%s} = %s$' % (d_sq, d_ans)
        th_da_1_s = '$\\sqrt{%s} = %s$' % (d_sq, d_wrong)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Vì $(%s)^2 = %s$ và $%s > 0$ nên $\\sqrt{%s} = %s$.' % (d_ans, d_sq, d_ans, d_sq, d_ans)
        
        vd_da_1_s = '\\True $\\sqrt{%s\\dfrac{%s}{%s}} = %s$' % (hs_whole, hs_num, hs_den, hs_dec)
        vd_da_1_d = '$\\sqrt{%s\\dfrac{%s}{%s}} = \\dfrac{%s}{%s}$' % (hs_whole, hs_num, hs_den, hs_bot, hs_top)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Đổi hỗn số sang phân số: $%s\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$. Do đó $\\sqrt{%s\\dfrac{%s}{%s}} = \\sqrt{\\dfrac{%s}{%s}} = \\dfrac{%s}{%s} = %s$.' % (hs_whole, hs_num, hs_den, hs_top*hs_top, hs_bot*hs_bot, hs_whole, hs_num, hs_den, hs_top*hs_top, hs_bot*hs_bot, hs_top, hs_bot, hs_dec)
        
        vdc_da_1_s = '\\True $\\sqrt{%s} + \\sqrt{\\dfrac{1}{%s}} = %s$' % (c1_in, c2_bot*c2_bot, tong_dung)
        vdc_da_1_d = '$\\sqrt{%s} + \\sqrt{\\dfrac{1}{%s}} = %s$' % (c1_in, c2_bot*c2_bot, tong_sai)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Ta có $\\sqrt{%s} + \\sqrt{\\dfrac{1}{%s}} = %s + \\dfrac{1}{%s} = %s + %s = %s$.' % (c1_in, c2_bot*c2_bot, fmt_dec(c1_out), c2_bot, fmt_dec(c1_out), fmt_dec(c2_out), tong_dung)
        
        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
            if 1 <= count_true_answers(answers) <= 3:
                break
                
        list_all = [(nb_da_1, loigiai_nb_1), (th_da_1, loigiai_th_1), (vd_da_1, loigiai_vd_1), (vdc_da_1, loigiai_vdc_1)]
        random.shuffle(list_all)
        shuffled_answers, shuffled_solutions = zip(*list_all)
        
        content = (
            '\\begin{minipage}{\\textwidth} \n'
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
            '\\end{ex}\n \\end{minipage}\n\n'
        )
        return content
