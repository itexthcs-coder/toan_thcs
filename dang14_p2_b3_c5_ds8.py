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
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang14_p2_b3_c5_ds8(self):
    # Dạng 14: Bài toán tính toán chỉ số tăng trưởng và tốc độ tăng trưởng phần trăm trên biểu đồ đoạn thẳng
    # Dãy kim ngạch xuất khẩu (tỉ USD)
    while True:
        v20 = Decimal(random.randint(280, 345)) / Decimal('100')
        v21 = v20 + Decimal(random.randint(25, 55)) / Decimal('100')
        v22 = v21 - Decimal(random.randint(15, 38)) / Decimal('100')
        v23 = v22 + Decimal(random.randint(175, 245)) / Decimal('100')
        v24 = max(v23 + Decimal(random.randint(105, 165)) / Decimal('100'), 2 * v20 + Decimal('0.35'))
        if v24 <= Decimal('7.80'):
            break

    diff_23_22 = v23 - v22
    pct_growth = (diff_23_22 * Decimal(100) / v22).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    double_20 = 2 * v20

    def fmt_vn(d):
        return str(d.quantize(Decimal('0.01'))).replace('.', ',')

    vals = [v20, v21, v22, v23, v24]
    vs = [fmt_vn(val) for val in vals]
    ys = [round(float(val) / 2.0, 2) for val in vals]

    diff_wrong = diff_23_22 + Decimal(random.choice(['-0.15', '0.15', '0.25']))
    pct_wrong = pct_growth + Decimal(random.choice(['-18.00', '-12.50', '12.50']))

    tikz_code = (
        '\\begin{center}\n' +
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n' +
        '\\draw[line width=1pt, ->] (0,0) -- (6.2,0) node[below] {Năm};\n' +
        '\\draw[line width=1pt, ->] (0,0) -- (0,4.2) node[left] {Kim ngạch (tỉ USD)};\n' +
        '\\foreach \\y/\\lbl in {1/2, 2/4, 3/6, 4/8}{\n' +
        '    \\draw[line width=1pt, dashed] (0,\\y) -- (5.8,\\y);\n' +
        '    \\node[left] at (0,\\y) {$\\lbl$};\n' +
        '}\n' +
        '\\node[below left] at (0,0) {$0$};\n' +
        '\\coordinate (P1) at (1.0,%s);\n' % ys[0] +
        '\\coordinate (P2) at (2.1,%s);\n' % ys[1] +
        '\\coordinate (P3) at (3.2,%s);\n' % ys[2] +
        '\\coordinate (P4) at (4.3,%s);\n' % ys[3] +
        '\\coordinate (P5) at (5.4,%s);\n' % ys[4] +
        '\\draw[line width=1pt] (P1)--(P2)--(P3)--(P4)--(P5);\n' +
        '\\fill (P1) circle (1pt) node[above] {$%s$};\n' % vs[0] +
        '\\fill (P2) circle (1pt) node[above] {$%s$};\n' % vs[1] +
        '\\fill (P3) circle (1pt) node[below] {$%s$};\n' % vs[2] +
        '\\fill (P4) circle (1pt) node[above left] {$%s$};\n' % vs[3] +
        '\\fill (P5) circle (1pt) node[above] {$%s$};\n' % vs[4] +
        '\\node[below] at (1.0,0) {$2020$};\n' +
        '\\node[below] at (2.1,0) {$2021$};\n' +
        '\\node[below] at (3.2,0) {$2022$};\n' +
        '\\node[below] at (4.3,0) {$2023$};\n' +
        '\\node[below] at (5.4,0) {$2024$};\n' +
        '\\end{tikzpicture}\n' +
        '\\end{center}'
    )

    noidungcauhoi = ('Biểu đồ đoạn thẳng dưới đây biểu diễn kim ngạch xuất khẩu rau quả của Việt Nam (tỉ USD) giai đoạn $2020 - 2024$:\n' +
                     tikz_code + '\n' +
                     'Xét tính đúng, sai của các khẳng định sau:')

    nb_da_1_d = '\\True Trong giai đoạn $2020 - 2024$, kim ngạch xuất khẩu rau quả chỉ giảm duy nhất vào năm $2022$'
    nb_da_1_s = 'Trong giai đoạn $2020 - 2024$, kim ngạch xuất khẩu rau quả tăng liên tục qua tất cả các năm'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True Mức tăng tuyệt đối của kim ngạch xuất khẩu năm $2023$ so với năm $2022$ là $%s$ tỉ USD' % fmt_vn(diff_23_22)
    th_da_1_s = 'Mức tăng tuyệt đối của kim ngạch xuất khẩu năm $2023$ so với năm $2022$ là $%s$ tỉ USD' % fmt_vn(diff_wrong)
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Tỉ lệ phần trăm tăng trưởng kim ngạch xuất khẩu năm $2023$ so với năm $2022$ đạt khoảng $%s\\%%$ (làm tròn đến chữ số thập phân thứ hai)' % fmt_vn(pct_growth)
    vd_da_1_s = 'Tỉ lệ phần trăm tăng trưởng kim ngạch xuất khẩu năm $2023$ so với năm $2022$ đạt khoảng $%s\\%%$' % fmt_vn(pct_wrong)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Kim ngạch xuất khẩu năm $2024$ đã tăng vượt mức gấp đôi so với năm $2020$'
    vdc_da_1_s = 'Kim ngạch xuất khẩu năm $2024$ tăng chưa đến gấp đôi so với năm $2020$'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)

        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)

        if 1 <= true_count <= 3:
            break

    loigiai_nb_1 = ('Đúng. Từ năm $2021$ ($%s$ tỉ USD) sang năm $2022$ ($%s$ tỉ USD) đường biểu diễn đi xuống, các năm còn lại đều đi lên.' % (vs[1], vs[2])) if '\\True' in nb_da_1 else ('Sai. Từ năm $2021$ ($%s$ tỉ USD) sang năm $2022$ ($%s$ tỉ USD) kim ngạch giảm xuống chứ không tăng liên tục.' % (vs[1], vs[2]))
    loigiai_th_1 = ('Đúng. Mức tăng tuyệt đối năm $2023$ so với năm $2022$ là $%s - %s = %s$ (tỉ USD).' % (vs[3], vs[2], fmt_vn(diff_23_22))) if '\\True' in th_da_1 else ('Sai. Mức tăng tuyệt đối năm $2023$ so với năm $2022$ là $%s - %s = %s$ (tỉ USD), không phải $%s$ tỉ USD.' % (vs[3], vs[2], fmt_vn(diff_23_22), fmt_vn(diff_wrong)))
    loigiai_vd_1 = ('Đúng. Tỉ lệ phần trăm tăng trưởng năm $2023$ so với năm $2022$ là $\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%%$.' % (fmt_vn(diff_23_22), vs[2], fmt_vn(pct_growth))) if '\\True' in vd_da_1 else ('Sai. Tỉ lệ phần trăm tăng trưởng năm $2023$ so với năm $2022$ là $\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%%$, không phải $%s\\%%$.' % (fmt_vn(diff_23_22), vs[2], fmt_vn(pct_growth), fmt_vn(pct_wrong)))
    loigiai_vdc_1 = ('Đúng. Gấp đôi kim ngạch năm $2020$ là $2 \\cdot %s = %s$ (tỉ USD). Năm $2024$ đạt $%s > %s$ (tỉ USD) nên đã tăng vượt hơn gấp đôi.' % (vs[0], fmt_vn(double_20), vs[4], fmt_vn(double_20))) if '\\True' in vdc_da_1 else ('Sai. Gấp đôi kim ngạch năm $2020$ là $2 \\cdot %s = %s$ (tỉ USD), nhỏ hơn mức $%s$ tỉ USD của năm $2024$.' % (vs[0], fmt_vn(double_20), vs[4]))

    list_nb_2 = [loigiai_nb_1]
    list_th_2 = [loigiai_th_1]
    list_vd_2 = [loigiai_vd_1]
    list_vdc_2 = [loigiai_vdc_1]

    # Gán lại vào list
    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]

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

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\choiceTFn \n' +
               '{' + str(shuffled_answers_nb[0]) + '}\n' +
               '{' + str(shuffled_answers_th[0]) + '}\n' +
               '{' + str(shuffled_answers_vd[0]) + '}\n' +
               '{' + str(shuffled_answers_vdc[0]) + '}\n' +
               '\\loigiai{ \n' +
               '\\begin{enumEX}[a)]{1} \n' +
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
