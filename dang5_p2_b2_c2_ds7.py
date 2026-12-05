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

def bt_dang5_p2_b2_c2_ds7(self):
    # Dạng 5: Tìm căn bậc hai số học bằng phương pháp phân tích ra thừa số nguyên tố
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        p1, p2, p3 = 2, 3, 5
        e1 = random.choice([2, 4])
        e2 = random.choice([2, 4])
        e3 = 2
        
        root_val = (p1 ** (e1 // 2)) * (p2 ** (e2 // 2)) * (p3 ** (e3 // 2))
        
        noidungcauhoi = 'Cho số tự nhiên $N = 2^%s \\cdot 3^%s \\cdot 5^%s$. Xét các khẳng định về $N$ và $\\sqrt{N}$:' % (e1, e2, e3)
        
        nb_da_1_d = '\\True $N$ là bình phương của một số tự nhiên'
        nb_da_1_s = '$N$ không chia hết cho $15$'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Ta có $N = 2^%s \\cdot 3^%s \\cdot 5^%s = (2^%s \\cdot 3^%s \\cdot 5)^2 = %s^2$ nên $N$ là bình phương của số tự nhiên $%s$.' % (e1, e2, e3, e1//2, e2//2, root_val, root_val)
        
        th_da_1_d = '\\True $\\sqrt{N} = 2^%s \\cdot 3^%s \\cdot 5$' % (e1//2, e2//2)
        th_da_1_s = '$\\sqrt{N} = 2^%s \\cdot 3^%s \\cdot 5^2$' % (e1//2, e2//2)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Vì $N = (2^%s \\cdot 3^%s \\cdot 5)^2$ nên $\\sqrt{N} = 2^%s \\cdot 3^%s \\cdot 5 = %s$.' % (e1//2, e2//2, e1//2, e2//2, root_val)
        
        vd_da_1_s = '\\True Giá trị của $\\sqrt{N}$ chia hết cho $6$'
        vd_da_1_d = 'Giá trị của $\\sqrt{N}$ là một số lẻ'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Vì $\\sqrt{N} = 2^%s \\cdot 3^%s \\cdot 5 = %s$ có chứa thừa số nguyên tố $2$ và $3$ nên $\\sqrt{N}$ chia hết cho $2 \\cdot 3 = 6$ (và là số chẵn).' % (e1//2, e2//2, root_val)
        
        vdc_da_1_s = '\\True $\\sqrt{4N} = %s$' % (2 * root_val)
        vdc_da_1_d = '$\\sqrt{4N} = %s$' % (4 * root_val)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Ta có $4N = 2^2 \\cdot N = 2^2 \\cdot (%s)^2 = (2 \\cdot %s)^2 = %s^2$, suy ra $\\sqrt{4N} = %s$.' % (root_val, root_val, 2 * root_val, 2 * root_val)
        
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
