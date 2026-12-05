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

def bt_dang12_p2_b2_c2_ds7(self):
    # Dạng 12: Bài toán hình học thuần túy về diện tích và cạnh hình vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        c1 = random.choice([11, 13, 14, 15, 16, 17])
        s1 = c1 * c1
        s2 = random.choice([10, 11, 13, 15, 17, 19])
        
        c3_base = random.choice([15, 25, 35])
        s3_str = fmt_dec((Decimal(str(c3_base)) / Decimal('10')) ** 2)
        c3_str = fmt_dec(Decimal(str(c3_base)) / Decimal('10'))
        p3_str = fmt_dec((Decimal(str(c3_base)) / Decimal('10')) * Decimal('4'))
        
        tikz_hv = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (2.4,0);\n'
            '\\coordinate (C) at (2.4,2.4);\n'
            '\\coordinate (D) at (0,2.4);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\node at (1.2,1.2) {$S$};\n'
            '\\node[below] at (1.2,0) {$a$};\n'
            '\\fill (A) circle (1pt);\n'
            '\\fill (B) circle (1pt);\n'
            '\\fill (C) circle (1pt);\n'
            '\\fill (D) circle (1pt);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = 'Một hình vuông có diện tích bằng $S$ và độ dài cạnh bằng $a$ (như hình vẽ). %s Xét mối quan hệ giữa diện tích và độ dài cạnh của hình vuông đó:' % tikz_hv
        
        nb_da_1_d = '\\True Nếu $S = %s\\text{ cm}^2$ thì độ dài cạnh hình vuông là $%s\\text{ cm}$' % (s1, c1)
        nb_da_1_s = 'Nếu $S = %s\\text{ cm}^2$ thì độ dài cạnh hình vuông là $%s\\text{ cm}$' % (s1, c1 + 2)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Độ dài cạnh hình vuông là $a = \\sqrt{S} = \\sqrt{%s} = %s\\text{ (cm)}$.' % (s1, c1)
        
        th_da_1_d = '\\True Nếu $S = %s\\text{ dm}^2$ thì độ dài cạnh hình vuông là một số vô tỉ' % s2
        th_da_1_s = 'Nếu $S = %s\\text{ dm}^2$ thì độ dài cạnh hình vuông là một số hữu tỉ' % s2
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Khi $S = %s\\text{ dm}^2$, độ dài cạnh hình vuông là $a = \\sqrt{%s}\\text{ (dm)}$. Vì $%s$ là số tự nhiên không chính phương nên $\\sqrt{%s}$ là số vô tỉ.' % (s2, s2, s2, s2)
        
        vd_da_1_s = '\\True Nếu diện tích hình vuông tăng gấp $9$ lần thì độ dài cạnh hình vuông tăng gấp $3$ lần'
        vd_da_1_d = 'Nếu diện tích hình vuông tăng gấp $9$ lần thì độ dài cạnh hình vuông tăng gấp $9$ lần'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Khi diện tích mới là $S\\text{\textquotesingle} = 9S$ thì cạnh mới là $a\\text{\textquotesingle} = \\sqrt{9S} = 3\\sqrt{S} = 3a$, tức là độ dài cạnh tăng gấp $3$ lần.'
        
        vdc_da_1_s = '\\True Nếu $S = %s\\text{ m}^2$ thì chu vi của hình vuông là $%s\\text{ m}$' % (s3_str, p3_str)
        vdc_da_1_d = 'Nếu $S = %s\\text{ m}^2$ thì chu vi của hình vuông là $%s\\text{ m}$' % (s3_str, c3_str)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Độ dài cạnh hình vuông là $a = \\sqrt{%s} = %s\\text{ (m)}$. Chu vi hình vuông là $4a = 4 \\cdot %s = %s\\text{ (m)}$.' % (s3_str, c3_str, c3_str, p3_str)
        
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
