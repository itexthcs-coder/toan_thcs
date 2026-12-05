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

def bt_dang14_p2_b1_c2_ds7(self):
    # Dạng 14: Ước lượng giá trị biểu thức phức tạp bằng cách làm tròn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a_int, b_int, c_int, ul_kq = random.choice([
            (20, 5, 10, 10),
            (30, 4, 10, 12),
            (20, 6, 10, 12),
            (40, 3, 10, 12)
        ])
        so_1 = '%d,(8)' % (a_int - 1)
        so_1_005 = '%d,9' % (a_int - 1)
        so_2 = '%d,12' % b_int
        so_3 = '%d,89' % (c_int - 1)

        noidungcauhoi = ('''Cho biểu thức $E = \\dfrac{%s \\cdot %s}{%s}$.''' % (so_1, so_2, so_3))

        nb_da_1_d = '\\True Làm tròn các số trong biểu thức $E$ đến hàng đơn vị ta được các số lần lượt là $%d$; $%d$ và $%d$' % (a_int, b_int, c_int)
        nb_da_1_s = 'Làm tròn các số trong biểu thức $E$ đến hàng đơn vị ta được các số lần lượt là $%d$; $%d$ và $%d$' % (a_int - 1, b_int, c_int - 1)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Ta có $%s = %d,888... \\approx %d$; $%s \\approx %d$; $%s \\approx %d$.''' % (so_1, a_int - 1, a_int, so_2, b_int, so_3, c_int))

        th_da_1_d = '\\True Giá trị ước lượng của biểu thức $E$ sau khi làm tròn các số đến hàng đơn vị là $%d$' % ul_kq
        th_da_1_s = 'Giá trị ước lượng của biểu thức $E$ sau khi làm tròn các số đến hàng đơn vị là $%d$' % (ul_kq + 2)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Thay các giá trị đã làm tròn đến hàng đơn vị vào biểu thức $E$, ta được $E \\approx \\dfrac{%d \\cdot %d}{%d} = %d$.''' % (a_int, b_int, c_int, ul_kq))

        vd_da_1_d = '\\True Nếu làm tròn số $%s$ với độ chính xác $0,05$, ta được kết quả là $%s$' % (so_1, so_1_005)
        vd_da_1_s = 'Nếu làm tròn số $%s$ với độ chính xác $0,05$, ta được kết quả là $%d,8$' % (so_1, a_int - 1)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Độ chính xác $0,05$ tương ứng với việc làm tròn đến hàng phần mười. Vì $%s = %d,888...$ có chữ số hàng phần trăm là $8 > 5$ nên làm tròn đến hàng phần mười ta được $%s$.''' % (so_1, a_int - 1, so_1_005))

        vdc_da_1_d = '\\True Kết quả ước lượng $%d$ có sai lệch so với giá trị đúng của $E$ nhỏ hơn $1$ đơn vị' % ul_kq
        vdc_da_1_s = 'Kết quả ước lượng $%d$ có sai lệch so với giá trị đúng của $E$ lớn hơn $5$ đơn vị' % ul_kq
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Giá trị đúng của $E$ là $\\dfrac{\\left(%d + \\dfrac{8}{9}\\right) \\cdot %s}{%s} \\approx %s$. Sai lệch giữa kết quả ước lượng $%d$ và giá trị đúng của $E$ nhỏ hơn $1$ đơn vị.''' % (a_int - 1, so_2, so_3, fmt_vn(Decimal(str(((a_int - 1 + 8/9) * float(so_2.replace(',', '.'))) / float(so_3.replace(',', '.')))), '0.01'), ul_kq))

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
