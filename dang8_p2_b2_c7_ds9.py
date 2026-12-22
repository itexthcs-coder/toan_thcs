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
### CÔNG CỤ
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


def bt_dang8_p2_b2_c7_ds9(self):
    def fmt_vn(val):
        s = str(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    lop = random.choice(['9A', '9B', '9C', '9D', '9E', '9G'])
    valid_sets = []
    for cand_n in [32, 36, 40, 50]:
        for cf0 in range(6, 16):
            if (cf0 * 1000) % cand_n != 0:
                continue
            for cf1 in range(8, 17):
                if (cf1 * 1000) % cand_n != 0:
                    continue
                for cf3 in range(3, 11):
                    if (cf3 * 1000) % cand_n != 0:
                        continue
                    cf2 = cand_n - cf0 - cf1 - cf3
                    if 5 <= cf2 <= 13:
                        cp0 = fmt_vn(Decimal(cf0 * 100) / Decimal(cand_n))
                        if str(cf0) != cp0:
                            valid_sets.append((cand_n, cf0, cf1, cf2, cf3))
    n, f0, f1, f2, f3 = random.choice(valid_sets)
    p0 = fmt_vn(Decimal(f0 * 100) / Decimal(n))
    p1 = fmt_vn(Decimal(f1 * 100) / Decimal(n))
    p3 = fmt_vn(Decimal(f3 * 100) / Decimal(n))

    ys = [round(f / 5.0, 2) for f in (f0, f1, f2, f3)]
    wrong_n = n - 4
    wrong_p1 = fmt_vn(Decimal(f1 * 100) / Decimal(n) - Decimal('2.5'))
    wrong_p3 = fmt_vn(Decimal(f3 * 100) / Decimal(n) + Decimal('15'))

    hinh_doan_thang = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (0,0) -- (5.2,0) node[right] {Số lỗi};\n'
        '\\draw[line width=1pt, ->] (0,0) -- (0,3.6) node[above] {Số học sinh};\n'
        '\\foreach \\y/\\lbl in {1/5, 2/10, 3/15} {\n'
        '    \\draw[line width=1pt, dashed] (0,\\y) -- (4.8,\\y);\n'
        '    \\node[left] at (0,\\y) {$\\lbl$};\n'
        '}\n'
        '\\foreach \\x/\\lbl in {1/0, 2/1, 3/2, 4/3} {\n'
        '    \\node[below] at (\\x,0) {$\\lbl$};\n'
        '}\n'
        '\\draw[line width=1pt] (1,%s) -- (2,%s) -- (3,%s) -- (4,%s);\n'
        '\\fill (1,%s) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (2,%s) circle (1pt) node[above] {$%s$};\n'
        '\\fill (3,%s) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (4,%s) circle (1pt) node[above right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (
            ys[0], ys[1], ys[2], ys[3],
            ys[0], f0, ys[1], f1, ys[2], f2, ys[3], f3
        )
    )

    noidungcauhoi = ('Biểu đồ đoạn thẳng dưới đây biểu diễn số lỗi chính tả trong một bài kiểm tra của các học sinh lớp %s:%sXét tính đúng sai của các khẳng định sau:' % (lop, hinh_doan_thang))

    nb_da_1_d = '\\True Lớp %s có tất cả $%s$ học sinh làm bài kiểm tra' % (lop, n)
    nb_da_1_s = 'Lớp %s có tất cả $%s$ học sinh làm bài kiểm tra' % (lop, wrong_n)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True Tần số tương đối của học sinh không mắc lỗi chính tả nào ($0$ lỗi) là $%s\\%%$' % p0
    th_da_1_s = 'Tần số tương đối của học sinh không mắc lỗi chính tả nào ($0$ lỗi) là $%s\\%%$' % f0
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Tần số tương đối của học sinh mắc $1$ lỗi chính tả là $%s\\%%$' % p1
    vd_da_1_s = 'Tần số tương đối của học sinh mắc $1$ lỗi chính tả là $%s\\%%$' % wrong_p1
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Có $%s\\%%$ số học sinh của lớp mắc nhiều hơn $2$ lỗi chính tả' % p3
    vdc_da_1_s = 'Có $%s\\%%$ số học sinh của lớp mắc nhiều hơn $2$ lỗi chính tả' % wrong_p3
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    loigiai_nb_1 = ('Đúng. ' if '\\True' in nb_da_1 else 'Sai. ') + ('Tổng số học sinh làm bài kiểm tra là $n = %s + %s + %s + %s = %s$ (học sinh).' % (f0, f1, f2, f3, n))
    loigiai_th_1 = ('Đúng. ' if '\\True' in th_da_1 else 'Sai. ') + ('Có $%s$ học sinh mắc $0$ lỗi nên tần số tương đối là $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.' % (f0, f0, n, p0))
    loigiai_vd_1 = ('Đúng. ' if '\\True' in vd_da_1 else 'Sai. ') + ('Có $%s$ học sinh mắc $1$ lỗi nên tần số tương đối là $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.' % (f1, f1, n, p1))
    loigiai_vdc_1 = ('Đúng. ' if '\\True' in vdc_da_1 else 'Sai. ') + ('Học sinh mắc nhiều hơn $2$ lỗi là nhóm mắc $3$ lỗi, gồm $%s$ học sinh, chiếm $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.' % (f3, f3, n, p3))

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

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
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
