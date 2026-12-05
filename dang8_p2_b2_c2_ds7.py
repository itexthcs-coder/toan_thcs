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

def bt_dang8_p2_b2_c2_ds7(self):
    # Dạng 8: Tìm số chưa biết x trong đẳng thức dạng căn bậc hai số học
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a1 = random.choice([4, 9, 16, 25])
        x1 = a1 * a1
        
        d_a = random.choice([2, 3, 4, 6, 7, 8])
        a2_str = fmt_dec(Decimal(str(d_a)) / Decimal('10'))
        x2_str = fmt_dec((Decimal(str(d_a)) / Decimal('10')) ** 2)
        
        neg_val = random.choice([2, 3, 5, 7, 9])
        
        rhs4 = random.choice([3, 5, 7])
        x4 = (rhs4 * rhs4 - 1) // 2
        
        noidungcauhoi = 'Xét điều kiện và nghiệm của các đẳng thức chứa dấu căn bậc hai số học sau. Khẳng định nào đúng, khẳng định nào sai?'
        
        nb_da_1_d = '\\True Nếu $\\sqrt{x} = %s$ thì $x = %s$' % (a1, x1)
        nb_da_1_s = 'Nếu $\\sqrt{x} = %s$ thì $x = %s$' % (a1, int(math.sqrt(a1)))
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Theo định nghĩa căn bậc hai số học, $\\sqrt{x} = %s$ ($x \\ge 0$) khi và chỉ khi $x = %s^2 = %s$.' % (a1, a1, x1)
        
        th_da_1_d = '\\True Nếu $\\sqrt{x} = %s$ thì $x = %s$' % (a2_str, x2_str)
        th_da_1_s = 'Nếu $\\sqrt{x} = %s$ thì $x = %s$' % (a2_str, fmt_dec(Decimal(str(d_a*d_a)) / Decimal('10')))
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Ta có $\\sqrt{x} = %s \\Rightarrow x = (%s)^2 = %s$.' % (a2_str, a2_str, x2_str)
        
        vd_da_1_s = '\\True Không tồn tại số $x$ nào thỏa mãn $\\sqrt{x} = -%s$' % neg_val
        vd_da_1_d = 'Nếu $\\sqrt{x} = -%s$ thì $x = %s$' % (neg_val, neg_val * neg_val)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Vì căn bậc hai số học $\\sqrt{x}$ luôn không âm với mọi $x \\ge 0$, còn $-%s < 0$ nên không tồn tại giá trị nào của $x$ thỏa mãn $\\sqrt{x} = -%s$.' % (neg_val, neg_val)
        
        vdc_da_1_s = '\\True Nếu $\\sqrt{2x + 1} = %s$ thì $x = %s$' % (rhs4, x4)
        vdc_da_1_d = 'Nếu $\\sqrt{2x + 1} = %s$ thì $x = %s$' % (rhs4, (rhs4 - 1) // 2)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Ta có $\\sqrt{2x + 1} = %s \\Rightarrow 2x + 1 = %s^2 = %s \\Rightarrow 2x = %s \\Rightarrow x = %s$.' % (rhs4, rhs4, rhs4*rhs4, rhs4*rhs4 - 1, x4)
        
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
