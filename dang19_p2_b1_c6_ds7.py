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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_vn(val):
    if isinstance(val, int):
        return str(val)
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.numerator < 0:
            return '-\\frac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\frac{%s}{%s}' % (val.numerator, val.denominator)
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    s = str(val)
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def fmt_int_vn(n):
    s = f"{int(n):,}".replace(",", "\\,")
    return s

def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang19_p2_b1_c6_ds7(self):
    # Dạng 19: Ứng dụng trong nhiếp ảnh và thiết kế đồ họa (Thay đổi kích thước ảnh không biến dạng)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        configs = [
            (1920, 1080, 16, 9, 640, 360, 800, 500),
            (1920, 1080, 16, 9, 960, 540, 800, 500),
            (1600, 900, 16, 9, 640, 360, 800, 500),
            (1600, 1200, 4, 3, 640, 480, 800, 500),
            (1200, 900, 4, 3, 480, 360, 800, 500),
        ]
        w_orig, h_orig, rw, rh, w_new, h_new, w_test, h_test = random.choice(configs)
        str_worig = fmt_int_vn(w_orig)
        str_horig = fmt_int_vn(h_orig)
        f_test = Fraction(w_test, h_test)
        str_ftest = fmt_vn(f_test)

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (0,0) rectangle (3.2,1.8);\n'
            '\\node at (1.6,0.9) {Ảnh gốc};\n'
            '\\node[below] at (1.6,0) {$%s\\text{ px}$};\n'
            '\\node[left] at (0,0.9) {$%s\\text{ px}$};\n'
            '\\draw[line width=1pt] (4.6,0) rectangle (6.2,0.9);\n'
            '\\node at (5.4,0.45) {Ảnh mới};\n'
            '\\node[below] at (5.4,0) {$%s\\text{ px}$};\n'
            '\\node[left] at (4.6,0.45) {$h$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}\n'
        ) % (str_worig, str_horig, w_new)

        noidungcauhoi = (
            '''Một bức ảnh gốc trên máy tính có kích thước chiều rộng $%s\\text{ pixels}$ và chiều cao $%s\\text{ pixels}$. Minh muốn thu nhỏ bức ảnh này để chèn vào bài trình chiếu sao cho chiều rộng mới là $%s\\text{ pixels}$ và bức ảnh không bị méo hình (giữ nguyên tỉ lệ khung hình).\n%sXét tính đúng sai của các khẳng định sau:'''
            % (str_worig, str_horig, w_new, tikz_code)
        )

        nb_da_1_d = '\\True Tỉ lệ khung hình (chiều rộng : chiều cao) của bức ảnh gốc là $%s : %s$' % (rw, rh)
        nb_da_1_s = 'Tỉ lệ khung hình (chiều rộng : chiều cao) của bức ảnh gốc là $%s : %s$' % (rh, rw)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            '''Tỉ số giữa chiều rộng và chiều cao của bức ảnh gốc là $\\frac{%s}{%s} = \\frac{%s}{%s}$, tức là tỉ lệ khung hình $%s : %s$.'''
            % (str_worig, str_horig, rw, rh, rw, rh)
        )

        th_da_1_d = '\\True Gọi $h$ (pixels) là chiều cao của bức ảnh sau khi thu nhỏ, ta có tỉ lệ thức $\\frac{%s}{%s} = \\frac{%s}{h}$' % (str_worig, w_new, str_horig)
        th_da_1_s = 'Gọi $h$ (pixels) là chiều cao của bức ảnh sau khi thu nhỏ, ta có tỉ lệ thức $\\frac{%s}{%s} = \\frac{h}{%s}$' % (str_worig, w_new, str_horig)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            '''Để ảnh không bị méo hình thì tỉ số chiều rộng và chiều cao trước và sau khi thu nhỏ phải bằng nhau: $\\frac{%s}{%s} = \\frac{%s}{h}$, hay hoán vị trung tỉ ta được $\\frac{%s}{%s} = \\frac{%s}{h}$.'''
            % (str_worig, str_horig, w_new, str_worig, w_new, str_horig)
        )

        vd_da_1_d = '\\True Chiều cao của bức ảnh sau khi thu nhỏ là $%s\\text{ pixels}$' % h_new
        vd_da_1_s = 'Chiều cao của bức ảnh sau khi thu nhỏ là $%s\\text{ pixels}$' % (h_new + 60)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            '''Từ tỉ lệ thức $\\frac{%s}{%s} = \\frac{%s}{h} \\Rightarrow h = \\frac{%s \\cdot %s}{%s} = %s\\text{ (pixels)}$.'''
            % (str_worig, w_new, str_horig, w_new, str_horig, str_worig, h_new)
        )

        vdc_da_1_d = '\\True Nếu Minh chỉnh kích thước ảnh thành $%s \\times %s\\text{ pixels}$ thì bức ảnh sẽ bị biến dạng (không giữ nguyên tỉ lệ ban đầu)' % (w_test, h_test)
        vdc_da_1_s = 'Nếu Minh chỉnh kích thước ảnh thành $%s \\times %s\\text{ pixels}$ thì bức ảnh vẫn giữ nguyên được tỉ lệ khung hình ban đầu' % (w_test, h_test)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            '''Tỉ số kích thước mới là $\\frac{%s}{%s} = %s \\neq \\frac{%s}{%s}$ nên tỉ lệ khung hình bị thay đổi, làm bức ảnh bị biến dạng.'''
            % (w_test, h_test, str_ftest, rw, rh)
        )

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
