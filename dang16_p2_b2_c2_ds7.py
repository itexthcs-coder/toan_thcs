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

def bt_dang16_p2_b2_c2_ds7(self):
    # Dạng 16: Ứng dụng trong Quy hoạch & Đời sống (Đổi đất hình chữ nhật sang hình vuông)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        dai, rong, canh_hv = random.choice([
            (32, 18, 24),
            (36, 16, 24),
            (45, 20, 30),
            (50, 18, 30),
            (48, 27, 36)
        ])
        dien_tich = dai * rong
        cv_hcn = 2 * (dai + rong)
        cv_hv = 4 * canh_hv
        cong = random.choice([2, 3, 4])
        hang_rao = cv_hv - cong
        
        tikz_dat = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (3.2,0);\n'
            '\\coordinate (C) at (3.2,1.8);\n'
            '\\coordinate (D) at (0,1.8);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\node[below] at (1.6,0) {$%s\\text{ m}$};\n'
            '\\node[left] at (0,0.9) {$%s\\text{ m}$};\n'
            '\\coordinate (E) at (4.5,0);\n'
            '\\coordinate (F) at (6.9,0);\n'
            '\\coordinate (G) at (6.9,2.4);\n'
            '\\coordinate (H) at (4.5,2.4);\n'
            '\\draw[line width=1pt] (E)--(F)--(G)--(H)--cycle;\n'
            '\\node[below] at (5.7,0) {$a$};\n'
            '\\fill (A) circle (1pt); \\fill (B) circle (1pt); \\fill (C) circle (1pt); \\fill (D) circle (1pt);\n'
            '\\fill (E) circle (1pt); \\fill (F) circle (1pt); \\fill (G) circle (1pt); \\fill (H) circle (1pt);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}' % (dai, rong)
        )
        
        noidungcauhoi = 'Bác Nam có một mảnh vườn hình chữ nhật có chiều dài $%s\\text{ m}$ và chiều rộng $%s\\text{ m}$. Bác dự định đổi mảnh vườn này lấy một mảnh đất hình vuông cạnh $a$ có cùng diện tích để thuận tiện cho việc làm nhà xưởng (như hình minh họa). %s Xét tính đúng sai của các khẳng định sau:' % (dai, rong, tikz_dat)
        
        nb_da_1_d = '\\True Diện tích mảnh vườn hình chữ nhật của bác Nam là $%s\\text{ m}^2$' % dien_tich
        nb_da_1_s = 'Diện tích mảnh vườn hình chữ nhật của bác Nam là $%s\\text{ m}^2$' % cv_hcn
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Diện tích mảnh vườn hình chữ nhật là $S = %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.' % (dai, rong, dien_tich)
        
        th_da_1_d = '\\True Độ dài cạnh của mảnh đất hình vuông mới là $%s\\text{ m}$' % canh_hv
        th_da_1_s = 'Độ dài cạnh của mảnh đất hình vuông mới là $%s\\text{ m}$' % ((dai + rong) // 2)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Vì mảnh đất hình vuông có cùng diện tích $S = %s\\text{ m}^2$ nên độ dài cạnh hình vuông là $a = \\sqrt{%s} = %s\\text{ (m)}$.' % (dien_tich, dien_tich, canh_hv)
        
        vd_da_1_s = '\\True Chu vi mảnh đất hình vuông mới nhỏ hơn chu vi mảnh vườn hình chữ nhật ban đầu'
        vd_da_1_d = 'Chu vi mảnh đất hình vuông mới bằng chu vi mảnh vườn hình chữ nhật ban đầu'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Chu vi mảnh đất hình vuông là $4 \\cdot %s = %s\\text{ (m)}$, nhỏ hơn chu vi mảnh vườn hình chữ nhật ban đầu là $2 \\cdot (%s + %s) = %s\\text{ (m)}$.' % (canh_hv, cv_hv, dai, rong, cv_hcn)
        
        vdc_da_1_s = '\\True Nếu bác Nam làm hàng rào xung quanh mảnh đất hình vuông và chừa lại $%s\\text{ m}$ làm cổng thì chiều dài hàng rào cần làm là $%s\\text{ m}$' % (cong, hang_rao)
        vdc_da_1_d = 'Nếu bác Nam làm hàng rào xung quanh mảnh đất hình vuông và chừa lại $%s\\text{ m}$ làm cổng thì chiều dài hàng rào cần làm là $%s\\text{ m}$' % (cong, cv_hv + cong)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Chiều dài hàng rào cần làm bằng chu vi hình vuông trừ đi độ rộng cổng: $%s - %s = %s\\text{ (m)}$.' % (cv_hv, cong, hang_rao)
        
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
