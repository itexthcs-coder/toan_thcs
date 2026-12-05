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

def bt_dang6_p2_b1_c2_ds7(self):
    # Dạng 6: So sánh số thập phân vô hạn tuần hoàn với phân số và số thập phân hữu hạn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        d1, d2, tu_c, mau_c, lt_005 = random.choice([
            (3, 4, 17, 50, '0,3'),
            (2, 4, 6, 25, '0,2'),
            (5, 4, 27, 50, '0,5'),
            (7, 4, 37, 50, '0,7')
        ])
        so_a = '0,%d(%d)' % (d1, d2)
        so_b = '0,%d%d' % (d1, d2)
        kt_a = '0,%d%d%d%d...' % (d1, d2, d2, d2)
        hieu_ab = '0,00(%d)' % d2

        noidungcauhoi = ('''Cho ba số $a = %s$; $b = %s$ và $c = \\dfrac{%d}{%d}$.''' % (so_a, so_b, tu_c, mau_c))

        nb_da_1_d = '\\True Hai số $b$ và $c$ có giá trị bằng nhau'
        nb_da_1_s = 'Số $c$ lớn hơn số $b$'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Ta có $c = \\dfrac{%d}{%d} = \\dfrac{%d}{100} = %s = b$. Vậy hai số $b$ và $c$ có giá trị bằng nhau.''' % (tu_c, mau_c, tu_c * (100 // mau_c), so_b))

        th_da_1_d = '\\True Số $a$ lớn hơn số $b$'
        th_da_1_s = 'Số $a$ nhỏ hơn số $b$ vì $a$ có dấu ngoặc ở phần thập phân'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Khai triển $a = %s = %s$, còn $b = %s = %s000...$. So sánh chữ số hàng phần nghìn ta thấy $%d > 0$ nên $a > b$.''' % (so_a, kt_a, so_b, so_b, d2))

        vd_da_1_d = '\\True Hiệu $a - b$ bằng $%s$' % hieu_ab
        vd_da_1_s = 'Hiệu $a - b$ bằng $0,(%d)$' % d2
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Ta có $a - b = %s - %s = 0,00%d%d%d... = %s$.''' % (kt_a, so_b, d2, d2, d2, hieu_ab))

        vdc_da_1_d = '\\True Khi làm tròn cả ba số $a, b, c$ với độ chính xác $0,05$, ta đều thu được kết quả là $%s$' % lt_005
        vdc_da_1_s = 'Khi làm tròn cả ba số $a, b, c$ với độ chính xác $0,05$, kết quả làm tròn của $a$ lớn hơn của $b$'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Độ chính xác $0,05$ tương ứng với việc làm tròn đến hàng phần mười. Cả ba số $a = %s$, $b = %s$ và $c = %s$ đều có chữ số hàng phần mười là $%d$ và chữ số hàng phần trăm là $%d < 5$ nên khi làm tròn đến hàng phần mười đều cho kết quả là $%s$.''' % (kt_a, so_b, so_b, d1, d2, lt_005))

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
