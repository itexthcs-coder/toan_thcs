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

def bt_dang15_p2_b1_c2_ds7(self):
    # Dạng 15: Lập số thập phân vô hạn tuần hoàn thỏa mãn điều kiện tổ hợp
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        d_mid = random.randint(1, 4)
        d_max = random.randint(6, 9)
        so_max = '0,(%d%d0)' % (d_max, d_mid)
        so_min = '0,(0%d%d)' % (d_mid, d_max)
        so_min_sai = '0,(%d0%d)' % (d_mid, d_max)
        lt_max = fmt_vn(Decimal('0.%d%d0' % (d_max, d_mid)), '0.01')
        lt_min = fmt_vn(Decimal('0.0%d%d' % (d_mid, d_max)), '0.01')
        tong_lt = fmt_vn(Decimal('0.%d%d0' % (d_max, d_mid)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP) + Decimal('0.0%d%d' % (d_mid, d_max)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP), '0.01')

        noidungcauhoi = ('''Dùng ba chữ số $0; %d; %d$ (mỗi chữ số dùng đúng một lần) để viết các số thập phân vô hạn tuần hoàn có dạng $0,(abc)$, trong đó $abc$ là chu kì gồm $3$ chữ số.''' % (d_mid, d_max))

        nb_da_1_d = '\\True Có tất cả $6$ số thập phân vô hạn tuần hoàn thỏa mãn đề bài'
        nb_da_1_s = 'Có tất cả $4$ số thập phân vô hạn tuần hoàn thỏa mãn đề bài'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Với ba chữ số $0; %d; %d$ dùng mỗi chữ số đúng một lần để lập chu kì $abc$: có $3$ cách chọn chữ số $a$, $2$ cách chọn chữ số $b$ và $1$ cách chọn chữ số $c$. Vậy có tất cả $3 \\cdot 2 \\cdot 1 = 6$ số thập phân vô hạn tuần hoàn thỏa mãn.''' % (d_mid, d_max))

        th_da_1_d = '\\True Số lớn nhất trong các số lập được là $%s$' % so_max
        th_da_1_s = 'Số lớn nhất trong các số lập được là $0,(%d0%d)$' % (d_max, d_mid)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Để số $0,(abc)$ lớn nhất thì chữ số $a$ phải lớn nhất ($a = %d$), tiếp theo là $b = %d$ và $c = 0$. Vậy số lớn nhất lập được là $%s$.''' % (d_max, d_mid, so_max))

        vd_da_1_d = '\\True Số nhỏ nhất trong các số lập được là $%s$' % so_min
        vd_da_1_s = 'Số nhỏ nhất trong các số lập được là $%s$' % so_min_sai
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Vì $a$ đứng ở hàng phần mười nên để số $0,(abc)$ nhỏ nhất thì $a = 0$, tiếp theo $b = %d$ và $c = %d$. Vậy số nhỏ nhất lập được là $%s = 0,0%d%d0%d%d...$.''' % (d_mid, d_max, so_min, d_mid, d_max, d_mid, d_max))

        vdc_da_1_d = '\\True Khi làm tròn số lớn nhất và số nhỏ nhất lập được đến hàng phần trăm, tổng hai kết quả nhận được bằng $%s$' % tong_lt
        vdc_da_1_s = 'Khi làm tròn số lớn nhất và số nhỏ nhất lập được đến hàng phần trăm, tổng hai kết quả nhận được bằng $%s$' % fmt_vn(Decimal('0.%d%d0' % (d_max, d_mid)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP), '0.01')
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Làm tròn đến hàng phần trăm ta có: $%s = 0,%d%d0%d%d... \\approx %s$ và $%s = 0,0%d%d0%d%d... \\approx %s$. Tổng hai kết quả làm tròn là $%s + %s = %s$.''' % (so_max, d_max, d_mid, d_max, d_mid, lt_max, so_min, d_mid, d_max, d_mid, d_max, lt_min, lt_max, lt_min, tong_lt))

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
