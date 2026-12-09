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

def bt_dang16_p2_b1_c6_ds7(self):
    # Dạng 16: Ứng dụng trong bản đồ địa lí và tỉ lệ xích
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        scale2 = 200000
        configs = [
            (500000, Decimal('6.4'), 32, Decimal('16')),
            (500000, Decimal('4.8'), 24, Decimal('12')),
            (500000, Decimal('7.2'), 36, Decimal('18')),
            (400000, Decimal('6.5'), 26, Decimal('13')),
            (400000, Decimal('8.5'), 34, Decimal('17')),
            (250000, Decimal('9.6'), 24, Decimal('12')),
        ]
        scale1, d_map1, d_real_km, d_map2 = random.choice(configs)
        d_real_cm = d_real_km * 100000
        str_scale1 = fmt_int_vn(scale1)
        str_scale2 = fmt_int_vn(scale2)
        str_dmap1 = fmt_vn(d_map1)
        str_dreal_cm = fmt_int_vn(d_real_cm)
        str_dmap2 = fmt_vn(d_map2)

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (0,0) rectangle (5.2,2.2);\n'
            '\\coordinate (A) at (1.1,0.7);\n'
            '\\coordinate (B) at (4.1,1.6);\n'
            '\\draw[line width=1pt, dashed] (A)--(B) node[midway, above, sloped] {$%s\\text{ cm}$};\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\node[below right] at (0.1,2.1) {Tỉ lệ $1 : %s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}\n'
        ) % (str_dmap1, str_scale1)

        noidungcauhoi = (
            '''Trên một tấm bản đồ hành chính tỉnh Tuyên Quang có tỉ lệ xích $1 : %s$, khoảng cách đường chim bay đo được giữa hai địa điểm $A$ và $B$ là $%s\\text{ cm}$. Gọi $x$ (cm) là khoảng cách thực tế giữa hai địa điểm đó.\n%sXét tính đúng sai của các khẳng định sau:'''
            % (str_scale1, str_dmap1, tikz_code)
        )

        nb_da_1_d = '\\True Tỉ số giữa khoảng cách trên bản đồ và khoảng cách thực tế (cùng đơn vị đo) bằng $\\frac{1}{%s}$' % str_scale1
        nb_da_1_s = 'Tỉ số giữa khoảng cách trên bản đồ và khoảng cách thực tế (cùng đơn vị đo) bằng $%s$' % str_scale1
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            '''Theo ý nghĩa của tỉ lệ xích $1 : %s$, tỉ số giữa độ dài thu nhỏ trên bản đồ và độ dài thực tế (cùng đơn vị đo) bằng $\\frac{1}{%s}$.'''
            % (str_scale1, str_scale1)
        )

        th_da_1_d = '\\True Ta thiết lập được tỉ lệ thức $\\frac{%s}{x} = \\frac{1}{%s}$' % (str_dmap1, str_scale1)
        th_da_1_s = 'Ta thiết lập được tỉ lệ thức $\\frac{x}{%s} = \\frac{1}{%s}$' % (str_dmap1, str_scale1)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            '''Vì khoảng cách trên bản đồ là $%s\\text{ cm}$ và khoảng cách thực tế là $x\\text{ cm}$ nên ta có tỉ lệ thức $\\frac{%s}{x} = \\frac{1}{%s}$.'''
            % (str_dmap1, str_dmap1, str_scale1)
        )

        vd_da_1_d = '\\True Khoảng cách thực tế giữa hai địa điểm $A$ và $B$ là $%s\\text{ km}$' % d_real_km
        vd_da_1_s = 'Khoảng cách thực tế giữa hai địa điểm $A$ và $B$ là $%s\\text{ km}$' % (d_real_km * 10)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            '''Từ tỉ lệ thức $\\frac{%s}{x} = \\frac{1}{%s} \\Rightarrow x = %s \\cdot %s = %s\\text{ (cm)}$. Đổi đơn vị: $%s\\text{ cm} = %s\\text{ km}$.'''
            % (str_dmap1, str_scale1, str_dmap1, str_scale1, str_dreal_cm, str_dreal_cm, d_real_km)
        )

        vdc_da_1_d = '\\True Nếu trên một bản đồ khác có tỉ lệ $1 : %s$, khoảng cách giữa $A$ và $B$ sẽ đo được là $%s\\text{ cm}$' % (str_scale2, str_dmap2)
        vdc_da_1_s = 'Nếu trên một bản đồ khác có tỉ lệ $1 : %s$, khoảng cách giữa $A$ và $B$ sẽ đo được là $%s\\text{ cm}$' % (str_scale2, fmt_vn(d_map2 / Decimal(2)))
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            '''Gọi $y\\text{ (cm)}$ là khoảng cách giữa $A$ và $B$ trên bản đồ tỉ lệ $1 : %s$. Ta có tỉ lệ thức $\\frac{y}{%s} = \\frac{1}{%s} \\Rightarrow y = \\frac{%s}{%s} = %s\\text{ (cm)}$.'''
            % (str_scale2, str_dreal_cm, str_scale2, str_dreal_cm, str_scale2, str_dmap2)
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
