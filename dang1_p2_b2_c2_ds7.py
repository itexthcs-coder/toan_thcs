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

def bt_dang1_p2_b2_c2_ds7(self):
    # Dạng 1: Phân loại số hữu tỉ và số vô tỉ qua biểu diễn thập phân
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        chu_ki = random.choice(['123', '45', '36', '142857', '27', '81'])
        so_a = '0,%s%s%s...' % (chu_ki, chu_ki, chu_ki)
        
        d1 = random.choice([1, 2, 3, 5, 7])
        so_b = '0,%s%s%s%s%s%s%s%s...' % (d1, d1+1, d1+2, d1+3, d1+4, d1+5, d1+6, d1+7)
        
        k = random.choice([1, 2, 3, 4, 5, 6, 7, 8, 9])
        so_c = '-2,0%s00%s000%s...' % (k, k, k)
        
        tu, mau = random.choice([(22, 7), (13, 6), (17, 11), (355, 113), (19, 12)])
        so_d = '\\dfrac{%s}{%s}' % (tu, mau)
        
        bang_minh_hoa = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|}\n'
            '\\hline\n'
            'Số $A$ & Số $B$ & Số $C$ & Số $D$ \\\\ \n'
            '\\hline\n'
            '$%s$ & $%s$ & $%s$ & $%s$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}' % (so_a, so_b, so_c, so_d)
        )
        
        noidungcauhoi = (
            'Cho bảng các số $A, B, C, D$ (trong đó phần thập phân của $B$ viết liên tiếp các số tự nhiên tăng dần, phần thập phân của $C$ có số chữ số $0$ xen giữa tăng dần): %s Xét tính đúng sai của các khẳng định sau:' % bang_minh_hoa
        )
        
        nb_da_1_d = '\\True Số $A$ là số thập phân vô hạn tuần hoàn nên $A \\in \\mathbb{Q}$'
        nb_da_1_s = 'Số $A$ có phần thập phân kéo dài vô hạn nên $A \\in \\mathbb{I}$'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Số $A = %s = 0,(%s)$ là số thập phân vô hạn tuần hoàn với chu kì $(%s)$ nên $A$ là số hữu tỉ ($A \\in \\mathbb{Q}$).' % (so_a, chu_ki, chu_ki)
        
        th_da_1_d = '\\True Số $B$ là số vô tỉ vì phần thập phân không có chu kì lặp lại'
        th_da_1_s = 'Số $B$ là số hữu tỉ vì có thể viết dưới dạng phân số tối giản'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Số $B = %s$ là số thập phân vô hạn không tuần hoàn nên $B$ là số vô tỉ ($B \\in \\mathbb{I}$).' % so_b
        
        vd_da_1_s = '\\True Số $C$ là số vô tỉ vì biểu diễn thập phân của nó vô hạn không tuần hoàn'
        vd_da_1_d = 'Số $C$ là số hữu tỉ vì các chữ số sau dấu phẩy xuất hiện theo quy luật'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Tuy các chữ số của $C = %s$ viết theo quy luật tăng dần số chữ số $0$ nhưng không lặp lại theo một chu kì cố định nào, do đó $C$ là số thập phân vô hạn không tuần hoàn nên $C$ là số vô tỉ.' % so_c
        
        vdc_da_1_s = '\\True Số $D$ là số hữu tỉ vì viết được dưới dạng phân số $\\dfrac{a}{b}$ với $a, b \\in \\mathbb{Z}, b \\neq 0$'
        vdc_da_1_d = 'Cả hai số $B$ và $D$ đều thuộc tập hợp số vô tỉ $\\mathbb{I}$'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Số $D = %s$ có dạng phân số với tử và mẫu là các số nguyên ($%s \\neq 0$) nên $D$ là số hữu tỉ, không thuộc tập hợp số vô tỉ $\\mathbb{I}$.' % (so_d, mau)
        
        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
            if 1 <= count_true_answers(answers) <= 3:
                break
                
        list_all = [
            (nb_da_1, loigiai_nb_1),
            (th_da_1, loigiai_th_1),
            (vd_da_1, loigiai_vd_1),
            (vdc_da_1, loigiai_vdc_1)
        ]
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
