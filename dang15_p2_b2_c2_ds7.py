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

def bt_dang15_p2_b2_c2_ds7(self):
    # Dạng 15: Sử dụng máy tính cầm tay kiểm tra tính chất số học của biểu thức chứa căn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        x_root = random.choice([35, 45, 55, 65])
        x_in = x_root * x_root
        y_in = x_in + 1
        y_dec = Decimal(str(math.sqrt(y_in)))
        y_round = fmt_dec(y_dec, '0.01')
        y_full = fmt_dec(y_dec.quantize(Decimal('0.000001'), rounding=ROUND_HALF_UP))
        
        z_root_int = random.choice([32, 39, 41, 48])
        z_root = Decimal(str(z_root_int)) / Decimal('10')
        z_in = z_root * z_root
        
        tong_xz = Decimal(str(x_root)) + z_root
        
        bang_gt = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            'Biểu thức $X$ & Biểu thức $Y$ & Biểu thức $Z$ \\\\ \n'
            '\\hline\n'
            '$\\sqrt{%s}$ & $\\sqrt{%s}$ & $\\sqrt{%s}$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}' % (x_in, y_in, fmt_dec(z_in))
        )
        
        noidungcauhoi = 'Dùng máy tính cầm tay để tính giá trị của các biểu thức $X, Y, Z$ cho trong bảng sau: %s Các kết quả và nhận xét sau đúng hay sai?' % bang_gt
        
        nb_da_1_d = '\\True $X = %s$ nên $%s$ là bình phương của một số tự nhiên' % (x_root, x_in)
        nb_da_1_s = '$X$ là một số thập phân vô hạn không tuần hoàn'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Bấm máy tính cầm tay ta được $\\sqrt{%s} = %s$, tức là $%s^2 = %s$.' % (x_in, x_root, x_root, x_in)
        
        th_da_1_d = '\\True $Y \\approx %s$ (làm tròn với độ chính xác $0,005$)' % y_round
        th_da_1_s = '$Y \\approx %s$ (làm tròn với độ chính xác $0,005$)' % fmt_dec(y_dec, '0.1')
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Bấm máy tính ta được $Y = \\sqrt{%s} = %s...$ Làm tròn với độ chính xác $0,005$ (tức làm tròn đến hàng phần trăm) ta được $Y \\approx %s$.' % (y_in, y_full, y_round)
        
        vd_da_1_s = '\\True $Z = %s$ nên $Z$ là một số hữu tỉ' % fmt_dec(z_root)
        vd_da_1_d = '$Z$ là một số vô tỉ vì $%s$ là số thập phân' % fmt_dec(z_in)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Bấm máy tính ta được $Z = \\sqrt{%s} = %s = \\dfrac{%s}{10}$ là số thập phân hữu hạn nên $Z$ là số hữu tỉ.' % (fmt_dec(z_in), fmt_dec(z_root), z_root_int)
        
        vdc_da_1_s = '\\True $X + Z = %s$' % fmt_dec(tong_xz)
        vdc_da_1_d = '$X + Z = %s$' % fmt_dec(tong_xz + Decimal('1'))
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Ta có $X + Z = %s + %s = %s$.' % (x_root, fmt_dec(z_root), fmt_dec(tong_xz))
        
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
