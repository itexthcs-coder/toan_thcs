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

def bt_dang3_p2_b1_c2_ds7(self):
    # Dạng 3: Chuyển đổi phân số sang số thập phân và nhận diện mẫu số
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k1 = random.choice([3, 7, 9])
        num_A = 2 * k1
        den_A = 5 * k1
        # A = 2/5 = 0,4
        k2 = random.choice([3, 5, 7])
        num_B = 5 * k2
        den_B = 12 * k2
        # B = 5/12 = 0,41(6); A + B = 49/60 = 0,81(6); A * B = 1/6 = 0,1(6)

        noidungcauhoi = ('''Cho hai phân số $A = \\dfrac{%d}{%d}$ và $B = \\dfrac{%d}{%d}$.''' % (num_A, den_A, num_B, den_B))

        nb_da_1_d = '\\True Phân số $A$ viết được dưới dạng số thập phân hữu hạn là $0,4$'
        nb_da_1_s = 'Phân số $A$ chưa tối giản nên viết được dưới dạng số thập phân vô hạn tuần hoàn'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Rút gọn phân số $A = \\dfrac{%d}{%d} = \\dfrac{2}{5}$. Vì mẫu số $5$ không có ước nguyên tố khác $2$ và $5$ nên $A = 0,4$ là số thập phân hữu hạn.''' % (num_A, den_A))

        th_da_1_d = '\\True Phân số $B$ rút gọn về tối giản có mẫu số chứa ước nguyên tố là $3$ nên viết được dưới dạng số thập phân vô hạn tuần hoàn'
        th_da_1_s = 'Phân số $B$ rút gọn về tối giản có mẫu số chỉ chứa ước nguyên tố $2$ nên viết được dưới dạng số thập phân hữu hạn'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Rút gọn phân số $B = \\dfrac{%d}{%d} = \\dfrac{5}{12}$. Ta có $12 = 2^2 \\cdot 3$ có ước nguyên tố là $3$ khác $2$ và $5$ nên $B = 0,41(6)$ là số thập phân vô hạn tuần hoàn.''' % (num_B, den_B))

        vd_da_1_d = '\\True Tổng $A + B$ viết được dưới dạng số thập phân vô hạn tuần hoàn với chu kì là $6$'
        vd_da_1_s = 'Tổng $A + B$ viết được dưới dạng số thập phân vô hạn tuần hoàn với chu kì là $16$'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Ta có $A + B = \\dfrac{2}{5} + \\dfrac{5}{12} = \\dfrac{24 + 25}{60} = \\dfrac{49}{60} = 0,81666... = 0,81(6)$, là số thập phân vô hạn tuần hoàn với chu kì là $6$.''')

        vdc_da_1_d = '\\True Tích $A \\cdot B$ viết được dưới dạng số thập phân vô hạn tuần hoàn là $0,1(6)$'
        vdc_da_1_s = 'Tích $A \\cdot B$ là một số thập phân hữu hạn'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Ta có $A \\cdot B = \\dfrac{2}{5} \\cdot \\dfrac{5}{12} = \\dfrac{1}{6} = 0,1666... = 0,1(6)$, là số thập phân vô hạn tuần hoàn.''' )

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
