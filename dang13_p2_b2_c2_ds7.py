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

def bt_dang13_p2_b2_c2_ds7(self):
    # Dạng 13: Bài toán hình học thuần túy về hình tròn và hằng số pi
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        r = random.choice([3, 4, 5, 6, 7])
        r_sq = r * r
        s_val = Decimal('3.14') * Decimal(str(r_sq))
        c_val = Decimal('2') * Decimal('3.14') * Decimal(str(r))
        
        tikz_ht = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (M) at (1.5,0);\n'
            '\\draw[line width=1pt] (O) circle (1.5);\n'
            '\\draw[line width=1pt] (O)--(M);\n'
            '\\fill (O) circle (1pt) node[left] {$O$};\n'
            '\\fill (M) circle (1pt);\n'
            '\\node[above] at (0.75,0) {$R$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = 'Cho một hình tròn tâm $O$ bán kính $R$ có diện tích $S = %s\\text{ cm}^2$ (như hình vẽ). Lấy $\\pi \\approx 3,14$ và áp dụng công thức $S = \\pi \\cdot R^2$. %s Các khẳng định sau đúng hay sai?' % (fmt_dec(s_val), tikz_ht)
        
        nb_da_1_d = '\\True Bình phương bán kính $R^2$ của hình tròn bằng $%s\\text{ cm}^2$' % r_sq
        nb_da_1_s = 'Bình phương bán kính $R^2$ của hình tròn bằng $%s\\text{ cm}^2$' % (r_sq * 2)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Từ công thức $S = \\pi \\cdot R^2$, ta có $R^2 = \\dfrac{S}{\\pi} = \\dfrac{%s}{3,14} = %s\\text{ (cm}^2\\text{)}$.' % (fmt_dec(s_val), r_sq)
        
        th_da_1_d = '\\True Bán kính $R$ của hình tròn bằng $%s\\text{ cm}$' % r
        th_da_1_s = 'Bán kính $R$ của hình tròn bằng $%s\\text{ cm}$' % r_sq
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Vì $R > 0$ và $R^2 = %s$ nên bán kính hình tròn là $R = \\sqrt{%s} = %s\\text{ (cm)}$.' % (r_sq, r_sq, r)
        
        vd_da_1_s = '\\True Đường kính của hình tròn là $%s\\text{ cm}$' % (2 * r)
        vd_da_1_d = 'Đường kính của hình tròn là $%s\\text{ cm}$' % r
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Đường kính của hình tròn gấp đôi bán kính nên bằng $2R = 2 \\cdot %s = %s\\text{ (cm)}$.' % (r, 2 * r)
        
        vdc_da_1_s = '\\True Chu vi của hình tròn (lấy $\\pi \\approx 3,14$) bằng $%s\\text{ cm}$' % fmt_dec(c_val)
        vdc_da_1_d = 'Chu vi của hình tròn (lấy $\\pi \\approx 3,14$) bằng $%s\\text{ cm}$' % fmt_dec(s_val)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Chu vi của hình tròn là $C = 2 \\cdot \\pi \\cdot R = 2 \\cdot 3,14 \\cdot %s = %s\\text{ (cm)}$.' % (r, fmt_dec(c_val))
        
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
