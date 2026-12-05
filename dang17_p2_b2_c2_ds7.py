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

def bt_dang17_p2_b2_c2_ds7(self):
    # Dạng 17: Ứng dụng trong Giao thông & Vật lí (Ước tính tốc độ xe qua vết phanh)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        d_val, prod_val, v_val = random.choice([
            (Decimal('14.4'), 3600, 60),
            (Decimal('19.6'), 4900, 70),
            (Decimal('25.6'), 6400, 80),
            (Decimal('32.4'), 8100, 90)
        ])
        v_limit = v_val - 10
        
        bang_gt = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|}\n'
            '\\hline\n'
            'Công thức ước tính & Độ dài vết trượt đo được tại hiện trường \\\\ \n'
            '\\hline\n'
            '$v = \\sqrt{250 \\cdot d}$ & $d = %s\\text{ m}$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}' % fmt_dec(d_val)
        )
        
        noidungcauhoi = 'Trong điều tra tai nạn giao thông, cảnh sát thường ước tính tốc độ $v$ (đơn vị: $\\text{km/h}$) của một chiếc ô tô ngay trước khi phanh gấp trên mặt đường nhựa khô bằng công thức liên hệ với độ dài vết trượt $d$ (đơn vị: $\\text{m}$) như bảng sau: %s Các khẳng định sau đúng hay sai?' % bang_gt
        
        nb_da_1_d = '\\True Tốc độ của xe ngay trước khi phanh được tính bằng biểu thức $\\sqrt{%s}$' % prod_val
        nb_da_1_s = 'Tốc độ của xe ngay trước khi phanh được tính bằng biểu thức $\\sqrt{%s}$' % (prod_val // 10)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Thay $d = %s$ vào công thức, ta được $250 \\cdot %s = %s$, nên tốc độ xe được tính bằng $\\sqrt{%s}$.' % (fmt_dec(d_val), fmt_dec(d_val), prod_val, prod_val)
        
        th_da_1_d = '\\True Tốc độ của xe ngay trước khi phanh là $%s\\text{ km/h}$' % v_val
        th_da_1_s = 'Tốc độ của xe ngay trước khi phanh là $%s\\text{ km/h}$' % (v_val - 15)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Ta có $v = \\sqrt{%s} = %s\\text{ (km/h)}$ (vì $%s^2 = %s$ và $%s > 0$).' % (prod_val, v_val, v_val, prod_val, v_val)
        
        vd_da_1_s = '\\True Nếu đoạn đường đó quy định tốc độ tối đa là $%s\\text{ km/h}$ thì tài xế đã chạy quá tốc độ cho phép' % v_limit
        vd_da_1_d = 'Nếu đoạn đường đó quy định tốc độ tối đa là $%s\\text{ km/h}$ thì tài xế vẫn chạy đúng tốc độ cho phép' % v_limit
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Vì tốc độ ước tính của xe là $%s\\text{ km/h} > %s\\text{ km/h}$ nên tài xế đã chạy quá tốc độ quy định.' % (v_val, v_limit)
        
        vdc_da_1_s = '\\True Nếu vết trượt dài gấp $4$ lần ($%s\\text{ m}$) thì tốc độ của xe trước khi phanh tăng gấp $2$ lần ($%s\\text{ km/h}$)' % (fmt_dec(d_val * 4), v_val * 2)
        vdc_da_1_d = 'Nếu vết trượt dài gấp đôi ($%s\\text{ m}$) thì tốc độ của xe trước khi phanh cũng tăng gấp đôi ($%s\\text{ km/h}$)' % (fmt_dec(d_val * 2), v_val * 2)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Khi $d\\text{\textquotesingle} = 4d$ thì $v\\text{\textquotesingle} = \\sqrt{250 \\cdot 4d} = \\sqrt{4 \\cdot %s} = 2 \\cdot %s = %s\\text{ (km/h)}$, tức là tốc độ tăng gấp $2$ lần (không phải khi $d$ tăng gấp đôi).' % (prod_val, v_val, v_val * 2)
        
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
