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

def bt_dang20_p2_b2_c2_ds7(self):
    # Dạng 20: Ứng dụng trong Kiến trúc & Thủ công mỹ nghệ (Cắt ghép hai tấm gỗ vuông)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        c1, c2, c_new = random.choice([(6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15)])
        s1 = c1 * c1
        s2 = c2 * c2
        s_new = s1 + s2
        cv_new = 4 * c_new
        
        tikz_go = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (0,0)--(1.2,0)--(1.2,1.2)--(0,1.2)--cycle;\n'
            '\\node at (0.6,0.6) {$S_1$};\n'
            '\\draw[line width=1pt] (1.7,0)--(3.3,0)--(3.3,1.6)--(1.7,1.6)--cycle;\n'
            '\\node at (2.5,0.8) {$S_2$};\n'
            '\\draw[line width=1pt, ->] (3.7,0.8)--(4.5,0.8);\n'
            '\\draw[line width=1pt] (4.9,0)--(6.9,0)--(6.9,2.0)--(4.9,2.0)--cycle;\n'
            '\\node at (5.9,1.0) {$S$};\n'
            '\\fill (0,0) circle (1pt); \\fill (1.2,0) circle (1pt); \\fill (1.2,1.2) circle (1pt); \\fill (0,1.2) circle (1pt);\n'
            '\\fill (1.7,0) circle (1pt); \\fill (3.3,0) circle (1pt); \\fill (3.3,1.6) circle (1pt); \\fill (1.7,1.6) circle (1pt);\n'
            '\\fill (4.9,0) circle (1pt); \\fill (6.9,0) circle (1pt); \\fill (6.9,2.0) circle (1pt); \\fill (4.9,2.0) circle (1pt);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = 'Một người thợ mộc có hai tấm gỗ hình vuông: tấm thứ nhất có diện tích $S_1 = %s\\text{ dm}^2$, tấm thứ hai có diện tích $S_2 = %s\\text{ dm}^2$. Người thợ muốn cưa và ghép toàn bộ hai tấm gỗ này (không hao hụt) để tạo thành một mặt bàn hình vuông duy nhất có diện tích $S$ bằng tổng diện tích hai tấm gỗ ban đầu (như hình minh họa). %s Các khẳng định sau đúng hay sai?' % (s1, s2, tikz_go)
        
        nb_da_1_d = '\\True Cạnh của hai tấm gỗ ban đầu lần lượt là $%s\\text{ dm}$ và $%s\\text{ dm}$' % (c1, c2)
        nb_da_1_s = 'Cạnh của hai tấm gỗ ban đầu lần lượt là $%s\\text{ dm}$ và $%s\\text{ dm}$' % (s1 // 2, s2 // 2)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Cạnh tấm gỗ thứ nhất là $\\sqrt{%s} = %s\\text{ (dm)}$, cạnh tấm gỗ thứ hai là $\\sqrt{%s} = %s\\text{ (dm)}$.' % (s1, c1, s2, c2)
        
        th_da_1_d = '\\True Diện tích của mặt bàn hình vuông sau khi ghép là $%s\\text{ dm}^2$' % s_new
        th_da_1_s = 'Diện tích của mặt bàn hình vuông sau khi ghép là $%s\\text{ dm}^2$' % ((c1 + c2) ** 2)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Diện tích mặt bàn mới bằng tổng diện tích hai tấm gỗ ban đầu: $S = %s + %s = %s\\text{ (dm}^2\\text{)}$.' % (s1, s2, s_new)
        
        vd_da_1_s = '\\True Cạnh của mặt bàn hình vuông mới nhỏ hơn tổng độ dài cạnh của hai tấm gỗ ban đầu'
        vd_da_1_d = 'Cạnh của mặt bàn hình vuông mới bằng tổng độ dài cạnh của hai tấm gỗ ban đầu'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Cạnh của mặt bàn hình vuông mới là $\\sqrt{%s} = %s\\text{ (dm)}$, nhỏ hơn tổng độ dài cạnh hai tấm gỗ ban đầu là $%s + %s = %s\\text{ (dm)}$.' % (s_new, c_new, c1, c2, c1 + c2)
        
        vdc_da_1_s = '\\True Chu vi của mặt bàn mới là $%s\\text{ dm}$' % cv_new
        vdc_da_1_d = 'Chu vi của mặt bàn mới là $%s\\text{ dm}$' % (4 * (c1 + c2))
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Chu vi của mặt bàn hình vuông mới là $4 \\cdot %s = %s\\text{ (dm)}$.' % (c_new, cv_new)
        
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
