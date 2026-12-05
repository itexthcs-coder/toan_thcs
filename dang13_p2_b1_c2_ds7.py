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

def bt_dang13_p2_b1_c2_ds7(self):
    # Dạng 13: Bài toán tìm số chưa biết dựa vào điều kiện làm tròn và độ chính xác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        nguyen = random.randint(2, 7)
        pm = random.randint(1, 8)
        kq_lt = '%d,%d' % (nguyen, pm + 1)
        so_x_str = '%d,%d\\overline{ab}' % (nguyen, pm)

        noidungcauhoi = ('''Cho số thập phân $x = %s$ (với $a, b$ là các chữ số từ $0$ đến $9$). Biết rằng khi làm tròn $x$ với độ chính xác $0,05$, ta được kết quả là $%s$.''' % (so_x_str, kq_lt))

        nb_da_1_d = '\\True Độ chính xác $0,05$ tương ứng với việc làm tròn $x$ đến hàng phần mười'
        nb_da_1_s = 'Độ chính xác $0,05$ tương ứng với việc làm tròn $x$ đến hàng phần trăm'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Vì $0,05$ bằng một nửa của $0,1$ nên độ chính xác $0,05$ tương ứng với việc làm tròn số $x$ đến hàng phần mười.''' )

        th_da_1_d = '\\True Chữ số $a$ phải thỏa mãn điều kiện $a \\ge 5$'
        th_da_1_s = 'Chữ số $a$ phải thỏa mãn điều kiện $a < 5$'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Khi làm tròn $x = %s$ đến hàng phần mười, chữ số hàng phần mười tăng từ $%d$ lên $%d$ nên chữ số đứng ngay sau nó ở hàng phần trăm là $a$ phải thỏa mãn $a \\ge 5$.''' % (so_x_str, pm, pm + 1))

        vd_da_1_d = '\\True Chữ số $b$ có thể nhận bất kì giá trị nào từ $0$ đến $9$'
        vd_da_1_s = 'Chữ số $b$ bắt buộc phải bằng $0$'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Quy tắc làm tròn đến hàng phần mười chỉ phụ thuộc vào chữ số hàng phần trăm $a$, không phụ thuộc vào chữ số hàng phần nghìn $b$. Do đó $b$ có thể nhận bất kì giá trị nào từ $0$ đến $9$.''' )

        vdc_da_1_d = '\\True Nếu $a = b$ thì $x$ là một số thập phân hữu hạn'
        vdc_da_1_s = 'Nếu $a = b$ thì $x$ là một số thập phân vô hạn tuần hoàn'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Nếu $a = b$ thì $x = %d,%daa$ chỉ có đúng $3$ chữ số ở phần thập phân nên $x$ là một số thập phân hữu hạn.''' % (nguyen, pm))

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
