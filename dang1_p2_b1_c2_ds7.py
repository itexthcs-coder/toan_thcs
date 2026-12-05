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

def bt_dang1_p2_b1_c2_ds7(self):
    # Dạng 1: Phân tích cấu tạo và tìm chữ số thứ n trong chu kì đơn (2 chữ số)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        nguyen = random.randint(1, 9)
        khong_th = random.randint(1, 9)
        c1 = random.randint(1, 8)
        c2 = random.choice([i for i in range(1, 10) if i != c1])
        chu_ki = '%d%d' % (c1, c2)
        so_viet_gon = '%d,%d(%s)' % (nguyen, khong_th, chu_ki)
        khai_trien = '%d,%d%s%s%s...' % (nguyen, khong_th, chu_ki, chu_ki, chu_ki)
        n_pos = random.choice([10, 12, 14, 16, 18, 20])
        # Vị trí 1 là khong_th, vị trí 2 là c1, vị trí 3 là c2 => chẵn >=2 là c1, lẻ >=3 là c2
        chu_so_dung = c1 if n_pos % 2 == 0 else c2
        chu_so_sai = c2 if n_pos % 2 == 0 else c1
        lam_tron_3 = fmt_vn(Decimal('%d.%d%d%d%d' % (nguyen, khong_th, c1, c2, c1)), '0.001')

        noidungcauhoi = ('''Cho số thập phân vô hạn tuần hoàn $x = %s$.''' % so_viet_gon)

        nb_da_1_d = '\\True Phần thập phân không tuần hoàn của $x$ có $1$ chữ số là $%d$' % khong_th
        nb_da_1_s = 'Phần thập phân không tuần hoàn của $x$ có $2$ chữ số là $%d%d$' % (khong_th, c1)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Ta có $x = %s = %s$, chữ số đứng ngay sau dấu phẩy và nằm ngoài dấu ngoặc đơn là $%d$ nên phần thập phân không tuần hoàn có $1$ chữ số là $%d$.''' % (so_viet_gon, khai_trien, khong_th, khong_th))

        th_da_1_d = '\\True Chu kì của $x$ gồm $2$ chữ số là $%s$' % chu_ki
        th_da_1_s = 'Chu kì của $x$ gồm $3$ chữ số là $%d%s$' % (khong_th, chu_ki)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Nhóm chữ số lặp lại vô hạn lần đặt trong dấu ngoặc đơn là $%s$ nên chu kì của $x$ gồm $2$ chữ số là $%s$.''' % (chu_ki, chu_ki))

        vd_da_1_d = '\\True Chữ số thập phân thứ $%d$ của $x$ là chữ số $%d$' % (n_pos, chu_so_dung)
        vd_da_1_s = 'Chữ số thập phân thứ $%d$ của $x$ là chữ số $%d$' % (n_pos, chu_so_sai)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Khai triển $x = %s$: chữ số thập phân thứ nhất là $%d$; từ chữ số thập phân thứ hai trở đi, các chữ số ở vị trí chẵn là $%d$ và các chữ số ở vị trí lẻ là $%d$. Vì $%d$ là số chẵn nên chữ số thập phân thứ $%d$ của $x$ là $%d$.''' % (khai_trien, khong_th, c1, c2, n_pos, n_pos, chu_so_dung))

        vdc_da_1_d = '\\True Khi làm tròn số $x$ với độ chính xác $0,0005$ ta được kết quả là $%s$' % lam_tron_3
        vdc_da_1_s = 'Khi làm tròn số $x$ với độ chính xác $0,0005$ ta được kết quả là $%d,%d%d%d$' % (nguyen, khong_th, c1, c2 + 1 if c2 < 9 else 0)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Độ chính xác $0,0005$ bằng một nửa đơn vị hàng phần nghìn nên ta làm tròn $x = %s$ đến hàng phần nghìn. Chữ số hàng phần chục nghìn là $%d$, áp dụng quy tắc làm tròn ta được kết quả là $%s$.''' % (khai_trien, c1, lam_tron_3))

        def count_true_answers(answers):
            return sum('\\True' in ans for ans in answers)

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            if 1 <= count_true_answers([nb_da_1, th_da_1, vd_da_1, vdc_da_1]) <= 3:
                break

        list_nb_1, list_nb_2 = [nb_da_1], [loigiai_nb_1]
        list_th_1, list_th_2 = [th_da_1], [loigiai_th_1]
        list_vd_1, list_vd_2 = [vd_da_1], [loigiai_vd_1]
        list_vdc_1, list_vdc_2 = [vdc_da_1], [loigiai_vdc_1]

        combined_nb = list(zip(list_nb_1, list_nb_2))
        combined_th = list(zip(list_th_1, list_th_2))
        combined_vd = list(zip(list_vd_1, list_vd_2))
        combined_vdc = list(zip(list_vdc_1, list_vdc_2))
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
