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

def bt_dang20_p2_b1_c2_ds7(self):
    # Dạng 20: Tính vận tốc trung bình trong giao thông (Chuyển động)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        quang_duong, gio_nguyen, phut_le, gio_tp, gio_sai, tu_vt, ck_vt, v_gon, v_005, v_chuc = random.choice([
            (140, 2, 15, '2,25', '2,15', 560, 2, '62,(2)', '62,2', 60),
            (149, 2, 15, '2,25', '2,15', 596, 2, '66,(2)', '66,2', 70),
            (167, 2, 15, '2,25', '2,15', 668, 2, '74,(2)', '74,2', 70)
        ])

        noidungcauhoi = ('''Một ô tô đi quãng đường dài $%d\\text{ km}$ hết thời gian là $%d\\text{ giờ } %d\\text{ phút}$.''' % (quang_duong, gio_nguyen, phut_le))

        nb_da_1_d = '\\True Thời gian ô tô đi hết quãng đường đổi ra giờ là $%s\\text{ giờ}$' % gio_tp
        nb_da_1_s = 'Thời gian ô tô đi hết quãng đường đổi ra giờ là $%s\\text{ giờ}$' % gio_sai
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Đổi $%d\\text{ giờ } %d\\text{ phút} = %d + \\dfrac{%d}{60} = %d + 0,25 = %s\\text{ giờ}$.''' % (gio_nguyen, phut_le, gio_nguyen, phut_le, gio_nguyen, gio_tp))

        th_da_1_d = '\\True Vận tốc trung bình của ô tô tính theo đơn vị $\\text{km/h}$ là số thập phân vô hạn tuần hoàn $%s$ có chu kì là $%d$' % (v_gon, ck_vt)
        th_da_1_s = 'Vận tốc trung bình của ô tô tính theo đơn vị $\\text{km/h}$ là một số thập phân hữu hạn'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Vận tốc trung bình của ô tô là $v = \\dfrac{%d}{%s} = \\dfrac{%d}{9} = %s\\text{ km/h}$, đây là số thập phân vô hạn tuần hoàn có chu kì là $%d$.''' % (quang_duong, gio_tp, tu_vt, v_gon, ck_vt))

        vd_da_1_d = '\\True Nếu đồng hồ tốc độ điện tử hiển thị vận tốc làm tròn với độ chính xác $0,05\\text{ km/h}$ thì trên màn hình sẽ hiện số $%s\\text{ km/h}$' % v_005
        vd_da_1_s = 'Nếu đồng hồ tốc độ điện tử hiển thị vận tốc làm tròn với độ chính xác $0,05\\text{ km/h}$ thì trên màn hình sẽ hiện số $%s\\text{ km/h}$' % v_005.replace(',2', ',3')
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Độ chính xác $0,05\\text{ km/h}$ tương ứng với việc làm tròn đến hàng phần mười. Vì $%s$ có chữ số hàng phần trăm là $%d < 5$ nên làm tròn đến hàng phần mười ta được $%s\\text{ km/h}$.''' % (v_gon, ck_vt, v_005))

        vdc_da_1_d = '\\True Khi làm tròn vận tốc trung bình đến hàng chục, ta được kết quả là $%d\\text{ km/h}$ với độ chính xác là $5\\text{ km/h}$' % v_chuc
        vdc_da_1_s = 'Khi làm tròn vận tốc trung bình đến hàng chục, ta được kết quả là $%d\\text{ km/h}$ với độ chính xác là $10\\text{ km/h}$' % v_chuc
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Làm tròn $%s$ đến hàng chục ta được $%d\\text{ km/h}$. Vì kết quả làm tròn đến hàng chục nên độ chính xác bằng một nửa của $10$, tức là $5\\text{ km/h}$.''' % (v_gon, v_chuc))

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
