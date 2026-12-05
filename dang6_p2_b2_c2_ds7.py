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

def bt_dang6_p2_b2_c2_ds7(self):
    # Dạng 6: So sánh hai căn bậc hai số học
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([4, 5, 6, 7, 8])
        k_sq = k * k
        b_in = k_sq + random.choice([1, 2, 3])
        c_in = k_sq - 1
        d_dec = Decimal(str(k)) - Decimal('0.1')
        d_sq = d_dec * d_dec
        
        tikz_truc = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0) -- (6,0);\n'
            '\\fill (1.2,0) circle (1pt) node[below] {$c$};\n'
            '\\fill (2.4,0) circle (1pt) node[below] {$d$};\n'
            '\\fill (3.6,0) circle (1pt) node[below] {$a$};\n'
            '\\fill (4.8,0) circle (1pt) node[below] {$b$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = 'Cho bốn số $a = %s$; $b = \\sqrt{%s}$; $c = \\sqrt{%s}$; $d = %s$. Xét tính đúng sai của các khẳng định sau:' % (k, b_in, c_in, fmt_dec(d_dec))
        
        nb_da_1_d = '\\True $a < b$'
        nb_da_1_s = '$a > b$'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Ta có $a = %s = \\sqrt{%s}$. Vì $%s < %s$ nên $\\sqrt{%s} < \\sqrt{%s}$, hay $a < b$.' % (k, k_sq, k_sq, b_in, k_sq, b_in)
        
        th_da_1_d = '\\True $c < a$'
        th_da_1_s = '$c > a$'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Vì $%s < %s$ nên $\\sqrt{%s} < \\sqrt{%s} = %s$, hay $c < a$.' % (c_in, k_sq, c_in, k_sq, k)
        
        vd_da_1_s = '\\True $d > c$'
        vd_da_1_d = '$d < c$'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Ta có $d^2 = (%s)^2 = %s > %s$, suy ra $d = \\sqrt{%s} > \\sqrt{%s} = c$.' % (fmt_dec(d_dec), fmt_dec(d_sq), c_in, fmt_dec(d_sq), c_in)
        
        vdc_da_1_s = '\\True Sắp xếp các số theo thứ tự tăng dần là: $c; d; a; b$'
        vdc_da_1_d = 'Sắp xếp các số theo thứ tự tăng dần là: $d; c; a; b$'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Từ các kết quả so sánh trên ta có $%s < %s < %s < %s$ nên $\\sqrt{%s} < %s < %s < \\sqrt{%s}$, tức là $c < d < a < b$. Minh họa trên trục số: %s' % (c_in, fmt_dec(d_sq), k_sq, b_in, c_in, fmt_dec(d_dec), k, b_in, tikz_truc)
        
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
