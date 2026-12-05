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

def bt_dang7_p2_b1_c2_ds7(self):
    # Dạng 7: Làm tròn số thập phân vô hạn tuần hoàn âm (Bẫy dấu âm)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        nguyen = random.randint(3, 8)
        d1 = random.randint(6, 8)
        c1 = random.randint(6, 8)
        c2 = random.randint(1, 4)
        so_m = '-%d,%d(%d%d)' % (nguyen, d1, c1, c2)
        kt_m = '-%d,%d%d%d%d%d...' % (nguyen, d1, c1, c2, c1, c2)
        lt_dv_dung = '-%d' % (nguyen + 1)
        lt_dv_sai = '-%d' % nguyen
        lt_005_dung = '-%d,%d' % (nguyen, d1 + 1)
        lt_005_sai = '-%d,%d' % (nguyen, d1)
        lt_pt_dung = '-%d,%d%d' % (nguyen, d1, c1)

        noidungcauhoi = ('''Cho số thập phân vô hạn tuần hoàn âm $M = %s$.''' % so_m)

        nb_da_1_d = '\\True Dạng khai triển của $M$ là $%s$' % kt_m
        nb_da_1_s = 'Dạng khai triển của $M$ là $-%d,%d%d%d%d%d...$' % (nguyen, d1, c1, d1, c1, d1)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Chu kì của $M = %s$ là $%d%d$ nên dạng khai triển của $M$ là $%s$.''' % (so_m, c1, c2, kt_m))

        th_da_1_d = '\\True Làm tròn $M$ đến hàng đơn vị ta được kết quả là $%s$' % lt_dv_dung
        th_da_1_s = 'Làm tròn $M$ đến hàng đơn vị ta được kết quả là $%s$' % lt_dv_sai
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Ta có $M = %s$. Chữ số hàng phần mười là $%d > 5$ nên khi làm tròn đến hàng đơn vị ta tăng chữ số hàng đơn vị của phần số tự nhiên từ $%d$ lên $%d$ và giữ nguyên dấu âm, được kết quả là $%s$.''' % (kt_m, d1, nguyen, nguyen + 1, lt_dv_dung))

        vd_da_1_d = '\\True Làm tròn $M$ với độ chính xác $0,05$ ta được kết quả là $%s$' % lt_005_dung
        vd_da_1_s = 'Làm tròn $M$ với độ chính xác $0,05$ ta được kết quả là $%s$' % lt_005_sai
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Độ chính xác $0,05$ tương ứng với việc làm tròn đến hàng phần mười. Chữ số hàng phần trăm của $M$ là $%d > 5$ nên làm tròn $M$ đến hàng phần mười ta được $%s$.''' % (c1, lt_005_dung))

        vdc_da_1_d = '\\True Giá trị làm tròn của $M$ đến hàng phần trăm lớn hơn giá trị đúng của $M$'
        vdc_da_1_s = 'Giá trị làm tròn của $M$ đến hàng phần trăm nhỏ hơn giá trị đúng của $M$'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Làm tròn $M = %s$ đến hàng phần trăm (chữ số hàng phần nghìn là $%d < 5$) ta được $%s$. Vì $%s > %s$ nên giá trị làm tròn của $M$ đến hàng phần trăm lớn hơn giá trị đúng của $M$.''' % (kt_m, c2, lt_pt_dung, lt_pt_dung, kt_m))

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
