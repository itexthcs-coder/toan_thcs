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

def bt_dang4_p2_b2_c2_ds7(self):
    # Dạng 4: Vận dụng hằng đẳng thức căn bậc hai số học của bình phương một số
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.randint(13, 25)
        b = random.randint(6, 12)
        c_dec = Decimal('0.5')
        
        hieu_bc = Decimal(str(b)) - c_dec
        val_m = Decimal(str(a)) - hieu_bc
        
        noidungcauhoi = 'Cho biểu thức $M = \\sqrt{(-%s)^2} - \\sqrt{%s^2} + \\sqrt{0,5^2}$. Các khẳng định sau đúng hay sai?' % (a, b)
        
        nb_da_1_d = '\\True $\\sqrt{(-%s)^2} = %s$' % (a, a)
        nb_da_1_s = '$\\sqrt{(-%s)^2} = -%s$' % (a, a)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Ta có $\\sqrt{(-%s)^2} = \\sqrt{%s^2} = %s$ (vì căn bậc hai số học của một số không âm luôn là một số không âm).' % (a, a, a)
        
        th_da_1_d = '\\True $\\sqrt{%s^2} - \\sqrt{0,5^2} = %s$' % (b, fmt_dec(hieu_bc))
        th_da_1_s = '$\\sqrt{%s^2} - \\sqrt{0,5^2} = %s$' % (b, fmt_dec(Decimal(str(b)) + c_dec))
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Ta có $\\sqrt{%s^2} - \\sqrt{0,5^2} = %s - 0,5 = %s$.' % (b, b, fmt_dec(hieu_bc))
        
        vd_da_1_s = '\\True Giá trị của biểu thức $M$ bằng $%s$' % fmt_dec(val_m)
        vd_da_1_d = 'Giá trị của biểu thức $M$ là một số tự nhiên'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Thay các giá trị vừa tính vào biểu thức $M$, ta được: $M = %s - %s + 0,5 = %s$ (không phải là số tự nhiên).' % (a, b, fmt_dec(val_m))
        
        vdc_da_1_s = '\\True $2M = %s$' % int(2 * val_m)
        vdc_da_1_d = '$2M = %s$' % (int(2 * val_m) + 2)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Vì $M = %s$ nên $2M = 2 \\cdot %s = %s$.' % (fmt_dec(val_m), fmt_dec(val_m), int(2 * val_m))
        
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
