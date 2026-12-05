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

def bt_dang10_p2_b2_c2_ds7(self):
    # Dạng 10: Phân tích tính chất của phép toán liên quan đến số vô tỉ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        p = random.choice([2, 3, 5, 7, 11])
        q = random.choice([2, 3, 4, 5, 6])
        
        noidungcauhoi = 'Cho $x$ là một số vô tỉ dương và $y$ là một số hữu tỉ khác $0$. Các nhận định tổng quát sau đúng hay sai?'
        
        nb_da_1_d = '\\True Số đối của $x$ là $-x$ cũng là một số vô tỉ'
        nb_da_1_s = 'Số đối của $x$ là $-x$ là một số hữu tỉ âm'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Biểu diễn thập phân của $-x$ chỉ thêm dấu trừ phía trước biểu diễn thập phân của $x$, nên vẫn là số thập phân vô hạn không tuần hoàn. Do đó $-x$ là số vô tỉ.'
        
        th_da_1_d = '\\True Bình phương của một số vô tỉ không phải lúc nào cũng là số hữu tỉ'
        th_da_1_s = 'Bình phương của mọi số vô tỉ đều là một số hữu tỉ'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Chẳng hạn $\\pi$ là số vô tỉ nhưng $\\pi^2$ vẫn là một số vô tỉ (chỉ có các số vô tỉ dạng $\\sqrt{a}$ với $a \\in \\mathbb{Q}^+$ mới có bình phương là số hữu tỉ).'
        
        vd_da_1_s = '\\True Tổng $x + y$ luôn là một số vô tỉ'
        vd_da_1_d = 'Tổng $x + y$ có thể là một số hữu tỉ'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Giả sử $x + y = r$ là số hữu tỉ thì $x = r - y$ cũng là số hữu tỉ (vô lí vì $x$ là số vô tỉ). Vậy tổng $x + y$ luôn là số vô tỉ.'
        
        vdc_da_1_s = '\\True Tích của hai số vô tỉ khác nhau có thể là một số hữu tỉ'
        vdc_da_1_d = 'Tích của hai số vô tỉ bất kì luôn là một số vô tỉ'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Xét hai số vô tỉ khác nhau là $\\sqrt{%s}$ và $\\sqrt{%s}$, tích của chúng là $\\sqrt{%s} \\cdot \\sqrt{%s} = \\sqrt{%s} = %s$ là một số hữu tỉ.' % (p, p*(q*q), p, p*(q*q), (p*q)**2, p*q)
        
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
