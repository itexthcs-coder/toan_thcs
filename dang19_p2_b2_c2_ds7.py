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

def bt_dang19_p2_b2_c2_ds7(self):
    # Dạng 19: Ứng dụng trong Thể thao & Sân bãi (Vòng tròn ném tạ)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        s_val = random.choice([Decimal('3.58'), Decimal('4.91'), Decimal('7.07'), Decimal('9.62')])
        r_sq = s_val / Decimal('3.14')
        r_val = Decimal(str(math.sqrt(float(r_sq))))
        r_round = fmt_dec(r_val, '0.01')
        c_val = Decimal('2') * Decimal('3.14') * r_val
        c_round = fmt_dec(c_val, '0.1')
        
        tikz_vc = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A) at (-1.4,0);\n'
            '\\coordinate (B) at (1.4,0);\n'
            '\\draw[line width=1pt] (O) circle (1.4);\n'
            '\\draw[line width=1pt, dashed] (A)--(B);\n'
            '\\fill (O) circle (1pt) node[above] {$O$};\n'
            '\\fill (A) circle (1pt); \\fill (B) circle (1pt);\n'
            '\\node[below] at (0.7,0) {$R$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = 'Trong môn điền kinh, khu vực đứng ném tạ của vận động viên là một vòng tròn bằng bê tông có diện tích $S = %s\\text{ m}^2$ (lấy $\\pi \\approx 3,14$). %s Xét tính đúng sai của các thông số kĩ thuật sau:' % (fmt_dec(s_val), tikz_vc)
        
        nb_da_1_d = '\\True Bán kính $R$ của vòng tròn ném tạ thỏa mãn $R^2 = \\dfrac{%s}{3,14}\\text{ m}^2$' % fmt_dec(s_val)
        nb_da_1_s = 'Bán kính $R$ của vòng tròn ném tạ thỏa mãn $R = \\dfrac{%s}{3,14}\\text{ m}$' % fmt_dec(s_val)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Từ công thức tính diện tích hình tròn $S = \\pi \\cdot R^2$, ta suy ra $R^2 = \\dfrac{S}{\\pi} = \\dfrac{%s}{3,14}\\text{ (m}^2\\text{)}$.' % fmt_dec(s_val)
        
        th_da_1_d = '\\True Bán kính của vòng tròn ném tạ (làm tròn với độ chính xác $0,005$) là $%s\\text{ m}$' % r_round
        th_da_1_s = 'Bán kính của vòng tròn ném tạ (làm tròn với độ chính xác $0,005$) là $%s\\text{ m}$' % fmt_dec(r_val, '0.1')
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Dùng máy tính cầm tay tính $R = \\sqrt{\\dfrac{%s}{3,14}} \\approx %s\\text{ (m)}$. Làm tròn với độ chính xác $0,005$ (hàng phần trăm) ta được $R \\approx %s\\text{ m}$.' % (fmt_dec(s_val), fmt_dec(r_val, '0.0001'), r_round)
        
        vd_da_1_s = '\\True Đường kính của vòng tròn ném tạ lớn hơn $2\\text{ m}$'
        vd_da_1_d = 'Đường kính của vòng tròn ném tạ nhỏ hơn $2\\text{ m}$'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Đường kính của vòng tròn là $d = 2R \\approx 2 \\cdot %s = %s\\text{ (m)} > 2\\text{ m}$.' % (r_round, fmt_dec(Decimal(r_round.replace(',', '.')) * 2))
        
        vdc_da_1_s = '\\True Nếu người ta sơn một đường viền trắng bao quanh mép vòng tròn thì độ dài đường sơn (làm tròn đến hàng phần mười) là $%s\\text{ m}$' % c_round
        vdc_da_1_d = 'Nếu người ta sơn một đường viền trắng bao quanh mép vòng tròn thì độ dài đường sơn (làm tròn đến hàng phần mười) là $%s\\text{ m}$' % fmt_dec(c_val + Decimal('1'), '0.1')
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Độ dài đường sơn chính là chu vi hình tròn: $C = 2 \\cdot \\pi \\cdot R \\approx 2 \\cdot 3,14 \\cdot %s \\approx %s\\text{ (m)}$.' % (fmt_dec(r_val, '0.001'), c_round)
        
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
