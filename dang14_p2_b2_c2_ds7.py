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

def bt_dang14_p2_b2_c2_ds7(self):
    # Dạng 14: Bài toán tìm số nguyên nằm giữa hai căn bậc hai số học
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        m_low = random.choice([2, 3, 4, 5])
        m_high = m_low + random.choice([4, 5])
        
        a_in = m_low * m_low + random.choice([1, 2])
        b_in = m_high * m_high + random.choice([1, 2])
        
        n_min = m_low + 1
        n_max = m_high
        ds_nguyen = list(range(n_min, n_max + 1))
        so_luong = len(ds_nguyen)
        tong_nguyen = sum(ds_nguyen)
        
        noidungcauhoi = 'Xét các số nguyên $n$ thỏa mãn điều kiện $\\sqrt{%s} < n < \\sqrt{%s}$. Các khẳng định sau đúng hay sai?' % (a_in, b_in)
        
        nb_da_1_d = '\\True Số nguyên nhỏ nhất thỏa mãn điều kiện trên là $%s$' % n_min
        nb_da_1_s = 'Số nguyên nhỏ nhất thỏa mãn điều kiện trên là $%s$' % m_low
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Vì $%s = %s^2 < %s < %s^2 = %s$ nên $%s < \\sqrt{%s} < %s$. Do đó số nguyên $n$ nhỏ nhất lớn hơn $\\sqrt{%s}$ là $%s$.' % (m_low*m_low, m_low, a_in, n_min, n_min*n_min, m_low, a_in, n_min, a_in, n_min)
        
        th_da_1_d = '\\True Số nguyên lớn nhất thỏa mãn điều kiện trên là $%s$' % n_max
        th_da_1_s = 'Số nguyên lớn nhất thỏa mãn điều kiện trên là $%s$' % (n_max + 1)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Vì $%s = %s^2 < %s < %s^2 = %s$ nên $%s < \\sqrt{%s} < %s$. Do đó số nguyên $n$ lớn nhất nhỏ hơn $\\sqrt{%s}$ là $%s$.' % (n_max*n_max, n_max, b_in, n_max+1, (n_max+1)**2, n_max, b_in, n_max+1, b_in, n_max)
        
        vd_da_1_s = '\\True Có tất cả $%s$ số nguyên $n$ thỏa mãn điều kiện đã cho' % so_luong
        vd_da_1_d = 'Có tất cả $%s$ số nguyên $n$ thỏa mãn điều kiện đã cho' % (so_luong + 1)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        ds_str = '; '.join(str(x) for x in ds_nguyen)
        loigiai_vd_1 = 'Các số nguyên $n$ thỏa mãn $%s \\le n \\le %s$ là $n \\in \\{%s\\}$. Vậy có tất cả $%s$ số nguyên.' % (n_min, n_max, ds_str, so_luong)
        
        vdc_da_1_s = '\\True Tổng các số nguyên $n$ thỏa mãn điều kiện trên bằng $%s$' % tong_nguyen
        vdc_da_1_d = 'Tổng các số nguyên $n$ thỏa mãn điều kiện trên bằng $%s$' % (tong_nguyen + m_low)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        sum_expr = ' + '.join(str(x) for x in ds_nguyen)
        loigiai_vdc_1 = 'Tổng các số nguyên $n$ thỏa mãn là: $%s = %s$.' % (sum_expr, tong_nguyen)
        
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
