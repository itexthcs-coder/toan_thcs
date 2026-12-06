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

def bt_dang12_p2_b1_c2_ds7(self):
    # Dạng 12: Xác định ngược hàng làm tròn và độ chính xác từ kết quả cho trước
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        nghin = random.randint(32, 68)
        tram = random.randint(6, 9)
        chuc = random.randint(1, 4)
        dv = random.randint(1, 9)
        d1 = random.randint(5, 9)
        c1 = random.randint(1, 4)
        c2 = random.randint(6, 9)
        so_n = '%d\\, %d%d%d,%d(%d%d)' % (nghin, tram, chuc, dv, d1, c1, c2)
        kt_n = '%d\\, %d%d%d,%d%d%d%d%d...' % (nghin, tram, chuc, dv, d1, c1, c2, c1, c2)
        kq_tram = '%d\\, %d00' % (nghin, tram)
        kq_chuc_dung = '%d\\, %d%d0' % (nghin, tram, chuc)
        kq_chuc_sai = '%d\\, %d%d0' % (nghin, tram, chuc + 1)

        noidungcauhoi = ('''Biết số $N = %s$ sau khi làm tròn cho kết quả là $%s$.''' % (so_n, kq_tram))

        nb_da_1_d = '\\True Số $N$ đã được làm tròn đến hàng trăm'
        nb_da_1_s = 'Số $N$ đã được làm tròn đến hàng chục'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Quan sát kết quả làm tròn $%s$ ta thấy hai chữ số hàng chục và hàng đơn vị đều bằng $0$, chữ số hàng trăm là $%d$ được giữ nguyên (do chữ số hàng chục là $%d < 5$) nên $N$ đã được làm tròn đến hàng trăm.''' % (kq_tram, tram, chuc))

        th_da_1_d = '\\True Độ chính xác của phép làm tròn này là $50$'
        th_da_1_s = 'Độ chính xác của phép làm tròn này là $100$'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Vì $N$ được làm tròn đến hàng trăm nên độ chính xác của kết quả làm tròn bằng một nửa của $100$, tức là $50$.''' )

        vd_da_1_d = '\\True Nếu làm tròn số $N$ với độ chính xác $5$, kết quả thu được là $%s$' % kq_chuc_dung
        vd_da_1_s = 'Nếu làm tròn số $N$ với độ chính xác $5$, kết quả thu được là $%s$' % kq_chuc_sai
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Độ chính xác $5$ tương ứng với việc làm tròn đến hàng chục. Chữ số hàng chục của $N$ là $%d$ và chữ số hàng đơn vị là $%d$, áp dụng quy tắc làm tròn ta được kết quả là $%s$.''' % (chuc, dv, kq_chuc_dung if dv < 5 else '%d\\, %d%d0' % (nghin, tram, chuc + 1)))

        # Đảm bảo dv < 5 để kq_chuc_dung luôn chính xác tuyệt đối!
        dv = random.randint(1, 4)
        so_n = '%d\\, %d%d%d,%d(%d%d)' % (nghin, tram, chuc, dv, d1, c1, c2)
        kt_n = '%d\\, %d%d%d,%d%d%d%d%d...' % (nghin, tram, chuc, dv, d1, c1, c2, c1, c2)
        noidungcauhoi = ('''Biết số $N = %s$ sau khi làm tròn cho kết quả là $%s$.''' % (so_n, kq_tram))
        loigiai_vd_1 = ('''Độ chính xác $5$ tương ứng với việc làm tròn đến hàng chục. Chữ số hàng chục của $N$ là $%d$ và chữ số hàng đơn vị là $%d < 5$ nên làm tròn đến hàng chục ta được $%s$.''' % (chuc, dv, kq_chuc_dung))

        vdc_da_1_d = '\\True Chữ số thập phân thứ $7$ của số $N$ là chữ số $%d$' % c2
        vdc_da_1_s = 'Chữ số thập phân thứ $7$ của số $N$ là chữ số $%d$' % c1
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Khai triển phần thập phân của $N = %s$: chữ số thập phân thứ nhất là $%d$; các vị trí chẵn là $%d$ và các vị trí lẻ từ thứ ba trở đi là $%d$. Vì $7$ là số lẻ nên chữ số thập phân thứ $7$ của $N$ là $%d$.''' % (kt_n, d1, c1, c2, c2))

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
