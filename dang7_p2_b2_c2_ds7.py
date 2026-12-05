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

def bt_dang7_p2_b2_c2_ds7(self):
    # Dạng 7: Tìm số chưa biết x trong đẳng thức dạng x^2 = a
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        r1 = random.choice([4, 5, 6, 7, 8, 9, 11])
        a1 = r1 * r1
        
        p_ir = random.choice([3, 5, 7, 10, 11, 13])
        
        r2 = random.choice([3, 4, 5, 6])
        shift = random.choice([1, 2, 3])
        x_pos = r2 + shift
        x_neg = -r2 + shift
        
        r3 = random.choice([4, 5, 6, 7])
        rhs3 = 2 * (r3 * r3)
        
        noidungcauhoi = 'Xét bài toán tìm số thực $x$ thỏa mãn các đẳng thức cho trước. Tính đúng sai của các kết luận sau như thế nào?'
        
        nb_da_1_d = '\\True Nếu $x^2 = %s$ thì $x = %s$ hoặc $x = -%s$' % (a1, r1, r1)
        nb_da_1_s = 'Nếu $x^2 = %s$ thì chỉ có duy nhất một giá trị $x = %s$' % (a1, r1)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Vì $(%s)^2 = %s$ và $(-%s)^2 = %s$ nên $x^2 = %s$ cho hai giá trị là $x = %s$ hoặc $x = -%s$.' % (r1, a1, r1, a1, a1, r1, r1)
        
        th_da_1_d = '\\True Nếu $x^2 = %s$ và $x > 0$ thì $x = \\sqrt{%s}$' % (p_ir, p_ir)
        th_da_1_s = 'Nếu $x^2 = %s$ và $x > 0$ thì $x$ là một số hữu tỉ' % p_ir
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Theo định nghĩa căn bậc hai số học, số $x > 0$ thỏa mãn $x^2 = %s$ là $x = \\sqrt{%s}$ (đây là một số vô tỉ vì $%s$ không phải là số chính phương).' % (p_ir, p_ir, p_ir)
        
        vd_da_1_s = '\\True Nếu $(x - %s)^2 = %s$ thì giá trị dương duy nhất của $x$ là $%s$' % (shift, r2*r2, x_pos)
        vd_da_1_d = 'Nếu $(x - %s)^2 = %s$ thì có hai giá trị dương của $x$ thỏa mãn' % (shift, r2*r2)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Ta có $(x - %s)^2 = %s$ suy ra $x - %s = %s$ hoặc $x - %s = -%s$, tức là $x = %s$ hoặc $x = %s$. Vậy giá trị dương duy nhất của $x$ là $%s$.' % (shift, r2*r2, shift, r2, shift, r2, x_pos, x_neg, x_pos)
        
        vdc_da_1_s = '\\True Nếu $2x^2 = %s$ và $x > 0$ thì $x = %s$' % (rhs3, r3)
        vdc_da_1_d = 'Nếu $2x^2 = %s$ và $x > 0$ thì $x = %s$' % (rhs3, r3*r3)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Ta có $2x^2 = %s \\Rightarrow x^2 = %s : 2 = %s$. Vì $x > 0$ nên $x = \\sqrt{%s} = %s$.' % (rhs3, rhs3, r3*r3, r3*r3, r3)
        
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
