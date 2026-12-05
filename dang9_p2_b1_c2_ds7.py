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

def fmt_vn(val, places=None):
    if places is not None:
        d = Decimal(str(val)).quantize(Decimal(places), rounding=ROUND_HALF_UP)
        s = format(d, 'f')
    else:
        s = str(val)
    return s.replace('.', ',')

def bt_dang9_p2_b1_c2_ds7(self):
    # Dạng 9: Chuyển đổi số thập phân vô hạn tuần hoàn đơn sang phân số
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a_dig = random.choice([2, 4, 5, 7, 8])
        b_dig = 9 - a_dig
        ck2, tu2, mau2 = random.choice([
            ('27', 3, 11),
            ('45', 5, 11),
            ('63', 7, 11),
            ('81', 9, 11)
        ])
        nguyen = random.randint(2, 5)
        ck3, tu3, mau3 = random.choice([
            ('18', 2, 11),
            ('36', 4, 11),
            ('54', 6, 11),
            ('72', 8, 11)
        ])

        noidungcauhoi = ('''Áp dụng quy tắc chuyển đổi $0,(1) = \\dfrac{1}{9}$; $0,(01) = \\dfrac{1}{99}$ để xét các số thập phân vô hạn tuần hoàn đơn.''')

        nb_da_1_d = '\\True Số $0,(%d)$ viết được dưới dạng phân số tối giản là $\\dfrac{%d}{9}$' % (a_dig, a_dig)
        nb_da_1_s = 'Số $0,(%d)$ viết được dưới dạng phân số tối giản là $\\dfrac{%d}{10}$' % (a_dig, a_dig)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Ta có $0,(%d) = %d \\cdot 0,(1) = %d \\cdot \\dfrac{1}{9} = \\dfrac{%d}{9}$ (phân số tối giản vì $\\text{ƯCLN}(%d, 9) = 1$).''' % (a_dig, a_dig, a_dig, a_dig, a_dig))

        th_da_1_d = '\\True Số $0,(%s)$ viết được dưới dạng phân số tối giản là $\\dfrac{%d}{%d}$' % (ck2, tu2, mau2)
        th_da_1_s = 'Số $0,(%s)$ viết được dưới dạng phân số tối giản là $\\dfrac{%s}{99}$' % (ck2, ck2)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Ta có $0,(%s) = %s \\cdot 0,(01) = \\dfrac{%s}{99} = \\dfrac{%d}{%d}$.''' % (ck2, ck2, ck2, tu2, mau2))

        vd_da_1_d = '\\True Tổng $0,(%d) + 0,(%d)$ bằng $1$' % (a_dig, b_dig)
        vd_da_1_s = 'Tổng $0,(%d) + 0,(%d)$ bằng $0,9$' % (a_dig, b_dig)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Ta có $0,(%d) + 0,(%d) = \\dfrac{%d}{9} + \\dfrac{%d}{9} = \\dfrac{9}{9} = 1$ (cũng chính là $0,(9) = 1$).''' % (a_dig, b_dig, a_dig, b_dig))

        vdc_da_1_d = '\\True Số $%d,(%s)$ viết được dưới dạng hỗn số là $%d\\dfrac{%d}{%d}$' % (nguyen, ck3, nguyen, tu3, mau3)
        vdc_da_1_s = 'Số $%d,(%s)$ viết được dưới dạng hỗn số là $%d\\dfrac{%s}{100}$' % (nguyen, ck3, nguyen, ck3)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Ta có $%d,(%s) = %d + 0,(%s) = %d + \\dfrac{%s}{99} = %d + \\dfrac{%d}{%d} = %d\\dfrac{%d}{%d}$.''' % (nguyen, ck3, nguyen, ck3, nguyen, ck3, nguyen, tu3, mau3, nguyen, tu3, mau3))

        def count_true_answers(answers):
            return sum('\\True' in ans for ans in answers)

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            if 1 <= count_true_answers([nb_da_1, th_da_1, vd_da_1, vdc_da_1]) <= 3:
                break

        combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
        combined_th = list(zip([th_da_1], [loigiai_th_1]))
        combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
        combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))
        random.shuffle(combined_nb)
        random.shuffle(combined_th)
        random.shuffle(combined_vd)
        random.shuffle(combined_vdc)
        shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
        shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
        shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
        shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
