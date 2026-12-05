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

def bt_dang9_p2_b2_c2_ds7(self):
    # Dạng 9: Tính giá trị biểu thức hỗn hợp giữa phép tính số học và căn bậc hai
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        u, v, w = random.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17)])
        m1 = random.choice([2, 3, 4])
        r1 = random.choice([5, 6, 7])
        m2 = random.choice([2, 3])
        r2 = random.choice([9, 10, 11, 12])
        
        part12 = m1 * r1 - m2 * r2
        val_p = part12 + w
        
        noidungcauhoi = 'Cho biểu thức $P = %s\\sqrt{%s} - %s\\sqrt{%s} + \\sqrt{%s + %s}$. Các khẳng định sau đúng hay sai?' % (m1, r1*r1, m2, r2*r2, u*u, v*v)
        
        nb_da_1_d = '\\True $\\sqrt{%s + %s} = %s$' % (u*u, v*v, w)
        nb_da_1_s = '$\\sqrt{%s + %s} = \\sqrt{%s} + \\sqrt{%s} = %s$' % (u*u, v*v, u*u, v*v, u + v)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Ta tính tổng trong dấu căn trước: $\\sqrt{%s + %s} = \\sqrt{%s} = %s$ (lưu ý $\\sqrt{a + b} \\neq \\sqrt{a} + \\sqrt{b}$ với $a, b > 0$).' % (u*u, v*v, w*w, w)
        
        th_da_1_d = '\\True Giá trị của $%s\\sqrt{%s} - %s\\sqrt{%s}$ bằng $%s$' % (m1, r1*r1, m2, r2*r2, part12)
        th_da_1_s = 'Giá trị của $%s\\sqrt{%s} - %s\\sqrt{%s}$ bằng $%s$' % (m1, r1*r1, m2, r2*r2, part12 + 4)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Ta có $%s\\sqrt{%s} - %s\\sqrt{%s} = %s \\cdot %s - %s \\cdot %s = %s - %s = %s$.' % (m1, r1*r1, m2, r2*r2, m1, r1, m2, r2, m1*r1, m2*r2, part12)
        
        vd_da_1_s = '\\True Giá trị của biểu thức $P$ bằng $%s$' % val_p
        vd_da_1_d = 'Giá trị của biểu thức $P$ bằng $%s$' % (part12 + u + v)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Thay các kết quả vào biểu thức $P$, ta được: $P = %s + %s = %s$.' % (part12, w, val_p)
        
        if val_p > 0:
            is_sq = (int(math.isqrt(val_p)) ** 2 == val_p)
            if is_sq:
                vdc_da_1_s = '\\True $\\sqrt{P} = %s$' % int(math.isqrt(val_p))
                vdc_da_1_d = '$\\sqrt{P}$ là một số vô tỉ'
                loigiai_vdc_1 = 'Vì $P = %s$ là số chính phương nên $\\sqrt{P} = \\sqrt{%s} = %s$.' % (val_p, val_p, int(math.isqrt(val_p)))
            else:
                vdc_da_1_s = '\\True $\\sqrt{P}$ là một số vô tỉ'
                vdc_da_1_d = '$\\sqrt{P}$ là một số hữu tỉ'
                loigiai_vdc_1 = 'Vì $P = %s$ là số tự nhiên không chính phương nên $\\sqrt{P} = \\sqrt{%s}$ là một số vô tỉ.' % (val_p, val_p)
        else:
            vdc_da_1_s = '\\True Không tồn tại $\\sqrt{P}$ vì $P < 0$'
            vdc_da_1_d = '$\\sqrt{P}$ là một số vô tỉ dương'
            loigiai_vdc_1 = 'Vì $P = %s < 0$ nên không tồn tại căn bậc hai số học của $P$.' % val_p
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
