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

def bt_dang18_p2_b2_c2_ds7(self):
    # Dạng 18: Ứng dụng trong Thiết kế & Công nghệ (Kích thước màn hình TV)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        rong, dai = random.choice([(60, 105), (50, 88), (70, 120), (54, 96)])
        tong_bp = rong * rong + dai * dai
        diag_cm = Decimal(str(math.sqrt(tong_bp)))
        diag_cm_round = fmt_dec(diag_cm, '0.1')
        inch_val = diag_cm / Decimal('2.54')
        inch_round = int(inch_val.quantize(Decimal('1'), rounding=ROUND_HALF_UP))
        
        tikz_tv = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (3.5,0);\n'
            '\\coordinate (C) at (3.5,2);\n'
            '\\coordinate (D) at (0,2);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt, dashed] (A)--(C);\n'
            '\\node[below] at (1.75,0) {$%s\\text{ cm}$};\n'
            '\\node[left] at (0,1) {$%s\\text{ cm}$};\n'
            '\\node[above left] at (1.8,1) {$d$};\n'
            '\\fill (A) circle (1pt); \\fill (B) circle (1pt); \\fill (C) circle (1pt); \\fill (D) circle (1pt);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}' % (dai, rong)
        )
        
        noidungcauhoi = 'Kích thước màn hình của một chiếc tivi được tính theo độ dài đường chéo $d$ (đơn vị: inch, với $1\\text{ inch} \\approx 2,54\\text{ cm}$). Biết rằng bình phương độ dài đường chéo của màn hình hình chữ nhật bằng tổng bình phương chiều dài và chiều rộng của nó. Một chiếc tivi có chiều rộng $%s\\text{ cm}$ và chiều dài $%s\\text{ cm}$ (như hình vẽ). %s Các nhận định sau đúng hay sai?' % (rong, dai, tikz_tv)
        
        nb_da_1_d = '\\True Độ dài đường chéo của màn hình tivi tính theo centimet là $\\sqrt{%s}\\text{ cm}$' % tong_bp
        nb_da_1_s = 'Độ dài đường chéo của màn hình tivi tính theo centimet là $\\sqrt{%s}\\text{ cm}$' % (rong + dai)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Ta có $d^2 = %s^2 + %s^2 = %s + %s = %s$, suy ra $d = \\sqrt{%s}\\text{ (cm)}$.' % (rong, dai, rong*rong, dai*dai, tong_bp, tong_bp)
        
        th_da_1_d = '\\True Độ dài đường chéo của màn hình tivi làm tròn đến hàng phần mười là $%s\\text{ cm}$' % diag_cm_round
        th_da_1_s = 'Độ dài đường chéo của màn hình tivi là một số tự nhiên'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Dùng máy tính cầm tay ta tính được $d = \\sqrt{%s} \\approx %s\\text{ (cm)}$ (làm tròn đến hàng phần mười).' % (tong_bp, diag_cm_round)
        
        vd_da_1_s = '\\True Chiếc tivi này thuộc dòng tivi kích thước khoảng $%s\\text{ inch}$' % inch_round
        vd_da_1_d = 'Chiếc tivi này thuộc dòng tivi kích thước $%s\\text{ inch}$' % (inch_round + 10)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Đổi sang đơn vị inch: $d \\approx %s : 2,54 \\approx %s\\text{ (inch)}$, làm tròn đến hàng đơn vị được $%s\\text{ inch}$.' % (diag_cm_round, fmt_dec(inch_val, '0.1'), inch_round)
        
        is_16_9 = (dai * 9 == rong * 16)
        if is_16_9:
            vdc_da_1_s = '\\True Tỉ lệ chiều dài trên chiều rộng của màn hình này đúng bằng tỉ lệ chuẩn $16 : 9$'
            vdc_da_1_d = 'Tỉ lệ chiều dài trên chiều rộng của màn hình này bằng $4 : 3$'
            loigiai_vdc_1 = 'Ta có $\\dfrac{%s}{%s} = \\dfrac{16}{9}$, đúng bằng tỉ lệ màn hình chuẩn $16 : 9$.' % (dai, rong)
        else:
            vdc_da_1_s = '\\True Tỉ lệ chiều dài trên chiều rộng của màn hình này khác tỉ lệ chuẩn $16 : 9$'
            vdc_da_1_d = 'Tỉ lệ chiều dài trên chiều rộng của màn hình này đúng bằng tỉ lệ chuẩn $16 : 9$'
            loigiai_vdc_1 = 'Ta có $\\dfrac{%s}{%s} \\neq \\dfrac{16}{9}$ (vì $%s \\cdot 9 = %s \\neq %s \\cdot 16 = %s$).' % (dai, rong, dai, dai*9, rong, rong*16)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        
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
