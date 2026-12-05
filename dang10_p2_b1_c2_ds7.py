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

def fmt_vn(val, places=None):
    if places is not None:
        d = Decimal(str(val)).quantize(Decimal(places), rounding=ROUND_HALF_UP)
        s = format(d, 'f')
    else:
        s = str(val)
    return s.replace('.', ',')

def bt_dang10_p2_b1_c2_ds7(self):
    # Dạng 10: Tính toán biểu thức có chứa số thập phân vô hạn tuần hoàn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        n_them = random.randint(1, 4)
        tu_2 = 3 * n_them + 2
        so_hh, k_val, k_nhan3 = random.choice([
            ('0,5', '1,5', '4,5'),
            ('0,25', '1,75', '5,25'),
            ('0,75', '1,25', '3,75')
        ])
        # Điều chỉnh tổng 0,(3) + n_them,(6) = 1/3 + n_them + 2/3 = n_them + 1
        tong_tn = n_them + 1
        k_val_dec = Decimal(str(tong_tn)) - Decimal(so_hh.replace(',', '.'))
        k_val_str = fmt_vn(k_val_dec)
        k_nhan3_str = fmt_vn(k_val_dec * Decimal('3'))

        noidungcauhoi = ('''Cho biểu thức $K = 0,(3) + %d,(6) - %s$.''' % (n_them, so_hh))

        nb_da_1_d = '\\True Giá trị của $0,(3)$ bằng $\\dfrac{1}{3}$'
        nb_da_1_s = 'Giá trị của $0,(3)$ bằng $\\dfrac{3}{10}$'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Ta có $0,(3) = 3 \\cdot 0,(1) = \\dfrac{3}{9} = \\dfrac{1}{3}$.''' )

        th_da_1_d = '\\True Tổng $0,(3) + %d,(6)$ bằng $%d$' % (n_them, tong_tn)
        th_da_1_s = 'Tổng $0,(3) + %d,(6)$ là một số thập phân vô hạn tuần hoàn' % n_them
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Ta có $%d,(6) = %d + 0,(6) = %d + \\dfrac{2}{3} = \\dfrac{%d}{3}$. Do đó $0,(3) + %d,(6) = \\dfrac{1}{3} + \\dfrac{%d}{3} = %d$.''' % (n_them, n_them, n_them, tu_2, n_them, tu_2, tong_tn))

        vd_da_1_d = '\\True Giá trị của biểu thức $K$ bằng $%s$ và là một số thập phân hữu hạn' % k_val_str
        vd_da_1_s = 'Giá trị của biểu thức $K$ là một số thập phân vô hạn tuần hoàn'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Thay vào biểu thức $K$ ta được $K = %d - %s = %s$. Đây là một số thập phân hữu hạn.''' % (tong_tn, so_hh, k_val_str))

        vdc_da_1_d = '\\True Nếu nhân $K$ với $3$ thì kết quả thu được bằng $%s$' % k_nhan3_str
        vdc_da_1_s = 'Nếu nhân $K$ với $3$ thì kết quả thu được bằng $%d$' % (tong_tn * 3)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Ta có $3 \\cdot K = 3 \\cdot %s = %s$.''' % (k_val_str, k_nhan3_str))

        def count_true_answers(answers):
            return sum('\\True' in ans for ans in answers)

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            if 1 <= count_true_answers([nb_da_1, th_da_1, vd_da_1, vdc_da_1]) <= 3:
                break

        combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
        combined_th = list(zip([th_da_1], [loigiai_th_1]))
        combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
        combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))
        random.shuffle(combined_nb)
        random.shuffle(combined_th)
        random.shuffle(combined_vd)
        random.shuffle(combined_vdc)
        shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
        shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
        shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
        shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
