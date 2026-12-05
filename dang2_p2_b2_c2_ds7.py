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

def bt_dang2_p2_b2_c2_ds7(self):
    # Dạng 2: Làm tròn số vô tỉ theo độ chính xác và chữ số thập phân
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        n = random.choice([11, 13, 14, 15, 17, 18, 19, 21, 22, 23, 26, 29, 31, 33, 37])
        val_dec = Decimal(str(math.sqrt(n)))
        str_full = fmt_dec(val_dec.quantize(Decimal('0.000000001'), rounding=ROUND_HALF_UP))
        
        r_unit = fmt_dec(val_dec, '1')
        r_tenth = fmt_dec(val_dec, '0.1')
        r_hundredth = fmt_dec(val_dec, '0.01')
        r_thousandth = fmt_dec(val_dec, '0.001')
        
        s_cut_hundredth = str_full[:4]
        if s_cut_hundredth == r_hundredth:
            s_cut_hundredth = fmt_dec(Decimal(r_hundredth.replace(',', '.')) - Decimal('0.01'))
            
        bang_mt = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|}\n'
            '\\hline\n'
            'Phép tính & Kết quả hiển thị trên máy tính cầm tay \\\\ \n'
            '\\hline\n'
            '$\\sqrt{%s}$ & $%s$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}' % (n, str_full)
        )
        
        noidungcauhoi = 'Sử dụng máy tính cầm tay tính giá trị của số vô tỉ $x = \\sqrt{%s}$ thu được bảng kết quả sau: %s Khi làm tròn số $x$, các khẳng định sau đúng hay sai?' % (n, bang_mt)
        
        nb_da_1_d = '\\True Làm tròn $x$ đến chữ số thập phân thứ hai ta được $%s$' % r_hundredth
        nb_da_1_s = 'Làm tròn $x$ đến chữ số thập phân thứ hai ta được $%s$' % s_cut_hundredth
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Số $x = %s...$ làm tròn đến chữ số thập phân thứ hai (hàng phần trăm) ta được $%s$.' % (str_full[:7], r_hundredth)
        
        th_da_1_d = '\\True Làm tròn $x$ với độ chính xác $0,05$ ta được $%s$' % r_tenth
        th_da_1_s = 'Làm tròn $x$ với độ chính xác $0,05$ ta được $%s$' % r_hundredth
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Để làm tròn với độ chính xác $0,05$, ta làm tròn số $x$ đến hàng phần mười, thu được kết quả là $%s$.' % r_tenth
        
        vd_da_1_s = '\\True Làm tròn $x$ với độ chính xác $0,0005$ ta được $%s$' % r_thousandth
        vd_da_1_d = 'Làm tròn $x$ với độ chính xác $0,0005$ ta được $%s$' % r_hundredth
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Để làm tròn với độ chính xác $0,0005$, ta làm tròn số $x$ đến hàng phần nghìn, thu được kết quả là $%s$.' % r_thousandth
        
        d_unit_val = Decimal(r_unit.replace(',', '.'))
        d_tenth_val = Decimal(r_tenth.replace(',', '.'))
        if d_unit_val <= d_tenth_val:
            vdc_da_1_s = '\\True Giá trị làm tròn của $x$ đến hàng đơn vị không lớn hơn giá trị làm tròn của $x$ đến hàng phần mười'
            vdc_da_1_d = 'Giá trị làm tròn của $x$ đến hàng đơn vị lớn hơn giá trị làm tròn của $x$ đến hàng phần mười'
            rel_str = '$%s \\le %s$' % (r_unit, r_tenth)
        else:
            vdc_da_1_s = '\\True Giá trị làm tròn của $x$ đến hàng đơn vị lớn hơn giá trị làm tròn của $x$ đến hàng phần mười'
            vdc_da_1_d = 'Giá trị làm tròn của $x$ đến hàng đơn vị nhỏ hơn giá trị làm tròn của $x$ đến hàng phần mười'
            rel_str = '$%s > %s$' % (r_unit, r_tenth)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Làm tròn $x$ đến hàng đơn vị ta được $%s$, làm tròn $x$ đến hàng phần mười ta được $%s$. Ta có %s.' % (r_unit, r_tenth, rel_str)
        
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
