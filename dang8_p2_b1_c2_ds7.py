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

def bt_dang8_p2_b1_c2_ds7(self):
    # Dạng 8: Phân biệt số thập phân vô hạn tuần hoàn và vô hạn không tuần hoàn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        nguyen = random.randint(1, 5)
        a = random.randint(1, 4)
        b = random.randint(1, 4)
        while b == a:
            b = random.randint(1, 4)
        so_x = '%d,%d%d%d%d%d%d...' % (nguyen, a, b, a, b, a, b)
        so_y = '%d,%d%d%d%d...' % (nguyen, a, b, b, b)
        so_z = '%d,%d%d%d%d%d%d%d%d%d%d...' % (nguyen, a, b, a, a, b, a, a, a, b, a)
        x_gon = '%d,(%d%d)' % (nguyen, a, b)
        y_gon = '%d,%d(%d)' % (nguyen, a, b)
        lt_0005 = '%d,%d%d' % (nguyen, a, b)

        noidungcauhoi = ('''Xét các số thập phân sau: $x = %s$; $y = %s$; $z = %s$ (số chữ số $%d$ xen giữa các chữ số $%d$ tăng dần).''' % (so_x, so_y, so_z, a, b))

        nb_da_1_d = '\\True Số $x$ có chu kì gồm $2$ chữ số, còn số $y$ có chu kì gồm $1$ chữ số'
        nb_da_1_s = 'Cả ba số $x, y, z$ đều là số thập phân vô hạn tuần hoàn'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Ta có $x = %s$ có chu kì $%d%d$ gồm $2$ chữ số; $y = %s$ có chu kì $%d$ gồm $1$ chữ số; còn $z$ là số thập phân vô hạn không tuần hoàn vì số chữ số $%d$ xen giữa các chữ số $%d$ tăng dần nên không có nhóm chữ số nào lặp lại cố định.''' % (x_gon, a, b, y_gon, b, a, b))

        th_da_1_d = '\\True Trong ba số trên, chỉ có $x$ và $y$ là số hữu tỉ'
        th_da_1_s = 'Cả ba số $x, y, z$ đều là số hữu tỉ'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Mọi số hữu tỉ đều viết được dưới dạng số thập phân hữu hạn hoặc vô hạn tuần hoàn. Vì $x$ và $y$ là các số thập phân vô hạn tuần hoàn nên $x$ và $y$ là số hữu tỉ, còn $z$ không phải là số hữu tỉ.''' )

        vd_da_1_d = '\\True Khi làm tròn cả ba số với độ chính xác $0,005$, kết quả thu được của $x$ và $z$ đều bằng $%s$' % lt_0005
        vd_da_1_s = 'Khi làm tròn cả ba số với độ chính xác $0,005$, kết quả thu được của cả ba số đều khác nhau'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Độ chính xác $0,005$ tương ứng với việc làm tròn đến hàng phần trăm. Cả $x = %s$ và $z = %s$ đều có hai chữ số thập phân đầu tiên là $%d%d$ và chữ số hàng phần nghìn là $%d < 5$ nên khi làm tròn đến hàng phần trăm đều cho kết quả là $%s$.''' % (so_x, so_z, a, b, a, lt_0005))

        vdc_da_1_d = '\\True Chữ số thập phân thứ $11$ của số $x$ là chữ số $%d$' % a
        vdc_da_1_s = 'Chữ số thập phân thứ $11$ của số $x$ là chữ số $%d$' % b
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Trong khai triển của $x = %s$, các chữ số thập phân ở vị trí lẻ là $%d$ và các chữ số ở vị trí chẵn là $%d$. Vì $11$ là số lẻ nên chữ số thập phân thứ $11$ của $x$ là $%d$.''' % (so_x, a, b, a))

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
