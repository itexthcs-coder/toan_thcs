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

def bt_dang18_p2_b1_c2_ds7(self):
    # Dạng 18: Ước lượng chi phí tiêu thụ điện năng/hóa đơn gia đình
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        kwh_lt = random.choice([199, 249, 299, 349])
        kwh_pm = random.randint(6, 9)
        kwh_str = '%d,%d' % (kwh_lt - 1, kwh_pm)
        gia_ck = random.randint(2, 4)
        gia_str = '2,1(%d)' % gia_ck
        tien_ul = kwh_lt * 2

        noidungcauhoi = ('''Trong tháng 11, gia đình bác Hùng sử dụng hết $%s$ kWh điện sinh hoạt. Biết đơn giá điện bình quân tính cả thuế là $%s$ nghìn đồng/kWh. Bác Hùng muốn ước lượng nhanh số tiền điện phải trả bằng cách làm tròn cả hai số liệu đến hàng đơn vị.''' % (kwh_str, gia_str))

        nb_da_1_d = '\\True Số điện tiêu thụ làm tròn đến hàng đơn vị là $%d$ kWh' % kwh_lt
        nb_da_1_s = 'Số điện tiêu thụ làm tròn đến hàng đơn vị là $%d$ kWh' % (kwh_lt - 1)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Số $%s$ có chữ số hàng phần mười là $%d > 5$ nên khi làm tròn đến hàng đơn vị ta được $%d$ kWh.''' % (kwh_str, kwh_pm, kwh_lt))

        th_da_1_d = '\\True Đơn giá điện bình quân làm tròn đến hàng đơn vị là $2$ nghìn đồng/kWh'
        th_da_1_s = 'Đơn giá điện bình quân làm tròn đến hàng đơn vị là $3$ nghìn đồng/kWh'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Ta có $%s = 2,1%d%d%d...$ có chữ số hàng phần mười là $1 < 5$ nên làm tròn đến hàng đơn vị ta được $2$ nghìn đồng/kWh.''' % (gia_str, gia_ck, gia_ck, gia_ck))

        vd_da_1_d = '\\True Số tiền điện ước lượng của gia đình bác Hùng theo cách tính trên là $%d\\, 000$ đồng' % tien_ul
        vd_da_1_s = 'Số tiền điện ước lượng của gia đình bác Hùng theo cách tính trên là $%d\\, 000$ đồng' % (kwh_lt * 3)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Số tiền điện ước lượng của gia đình bác Hùng là $%d \\cdot 2 = %d$ nghìn đồng, tức là $%d\\, 000$ đồng.''' % (kwh_lt, tien_ul, tien_ul))

        vdc_da_1_d = '\\True Nếu làm tròn đơn giá điện với độ chính xác $0,05$ nghìn đồng, đơn giá dùng để tính là $2,1$ nghìn đồng/kWh'
        vdc_da_1_s = 'Nếu làm tròn đơn giá điện với độ chính xác $0,05$ nghìn đồng, đơn giá dùng để tính là $2,2$ nghìn đồng/kWh'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Độ chính xác $0,05$ tương ứng với việc làm tròn đến hàng phần mười. Vì $%s = 2,1%d%d%d...$ có chữ số hàng phần trăm là $%d < 5$ nên làm tròn đến hàng phần mười ta được $2,1$ nghìn đồng/kWh.''' % (gia_str, gia_ck, gia_ck, gia_ck, gia_ck))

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
