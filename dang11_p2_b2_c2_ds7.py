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

def bt_dang11_p2_b2_c2_ds7(self):
    # Dạng 11: Tìm điều kiện để căn bậc hai số học của một biểu thức là số tự nhiên
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k_base, p_prime = random.choice([(3, 2), (2, 3), (2, 5), (3, 3), (2, 7)])
        coef_a = (k_base ** 2) * p_prime
        
        # Xét n < 30 để luôn có ít nhất 2 nghiệm (ví dụ p_prime=7 -> n=7, 28)
        valid_n = [p_prime * (m ** 2) for m in range(1, 6) if p_prime * (m ** 2) < 30]
        n1 = valid_n[0]
        k_at_n1 = k_base
        
        n2 = valid_n[1]
        k_at_n2 = 2 * k_base
        
        noidungcauhoi = 'Cho biểu thức $K = \\sqrt{%s \\cdot n}$ với $n$ là số tự nhiên khác $0$. Xét tính đúng sai của các khẳng định sau:' % coef_a
        
        nb_da_1_d = '\\True Với $n = %s$ thì $K = %s$' % (n1, k_at_n1)
        nb_da_1_s = 'Với $n = %s$ thì $K = %s$' % (n1, coef_a)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Với $n = %s$, ta có $K = \\sqrt{%s \\cdot %s} = \\sqrt{%s} = %s$.' % (n1, coef_a, n1, coef_a * n1, k_at_n1)
        
        th_da_1_d = '\\True Giá trị nhỏ nhất của $n$ để $K$ là số tự nhiên là $n = %s$' % n1
        th_da_1_s = 'Giá trị nhỏ nhất của $n$ để $K$ là số tự nhiên là $n = 1$'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Phân tích $%s = %s^2 \\cdot %s$. Để $K = \\sqrt{%s^2 \\cdot %s \\cdot n}$ là số tự nhiên thì $%s \\cdot n$ phải là số chính phương. Vì $n \\ge 1$ nên giá trị nhỏ nhất của $n$ là $n = %s$.' % (coef_a, k_base, p_prime, k_base, p_prime, p_prime, n1)
        
        vd_da_1_s = '\\True Với $n = %s$ thì $K$ là một số hữu tỉ' % n2
        vd_da_1_d = 'Với $n = %s$ thì $K$ là một số vô tỉ' % n2
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Với $n = %s$, ta có $K = \\sqrt{%s \\cdot %s} = \\sqrt{%s} = %s$, đây là một số tự nhiên nên cũng là một số hữu tỉ.' % (n2, coef_a, n2, coef_a * n2, k_at_n2)
        
        vdc_da_1_s = '\\True Có đúng $%s$ giá trị của $n < 30$ để $K$ là một số tự nhiên' % len(valid_n)
        vdc_da_1_d = 'Có đúng $%s$ giá trị của $n < 30$ để $K$ là một số tự nhiên' % (len(valid_n) + 1)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        ds_n_str = '; '.join(str(val) for val in valid_n)
        loigiai_vdc_1 = 'Các số tự nhiên $n < 30$ có dạng $n = %s \\cdot m^2$ ($m \\in \\mathbb{N}^*$) là $n \\in \\{%s\\}$. Vậy có đúng $%s$ giá trị thỏa mãn.' % (p_prime, ds_n_str, len(valid_n))
        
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
