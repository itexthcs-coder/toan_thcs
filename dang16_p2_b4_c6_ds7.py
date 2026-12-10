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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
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
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        s_val = float(val)
        if round(s_val * 100) == s_val * 100:
            s = str(s_val).rstrip('0').rstrip('.')
            return s.replace('.', ',')
        if val < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val)

def bt_dang16_p2_b4_c6_ds7(self):
    # Dạng 16: Chuyển động cơ học: Hệ thống bánh răng ăn khớp
    cap_rang = [
        (48, 32, 3, 2),
        (60, 40, 3, 2),
        (45, 30, 3, 2),
        (54, 36, 3, 2),
        (40, 25, 8, 5),
        (60, 45, 4, 3)
    ]
    z1, z2, p, q = random.choice(cap_rang)
    v1_a = random.choice([10, 12, 15])
    tong_rang = z1 * v1_a
    ts_v1_v2 = Fraction(q, p)
    ts_sai = Fraction(p, q)
    k1 = random.choice([4, 5, 6, 8])
    v1_c = k1 * q
    v2_c = k1 * p
    k2 = random.choice([10, 12, 15])
    v2_d = k2 * p
    v1_d = k2 * q

    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) circle (1.5cm);\n'
        '\\draw[line width=1pt] (2.5,0) circle (1.0cm);\n'
        '\\draw[line width=1pt] (0,0) circle (0.3cm);\n'
        '\\draw[line width=1pt] (2.5,0) circle (0.25cm);\n'
        '\\fill (0,0) circle (1pt) node[below=4pt] {$O_1$};\n'
        '\\fill (2.5,0) circle (1pt) node[below=4pt] {$O_2$};\n'
        '\\draw[line width=1pt, ->] (-0.6,1.65) arc (110:70:1.75cm);\n'
        '\\draw[line width=1pt, ->] (2.9,1.1) arc (70:110:1.15cm);\n'
        '\\node[below] at (0,-1.6) {Bánh răng 1 ($%s$ răng)};\n'
        '\\node[below] at (2.5,-1.6) {Bánh răng 2 ($%s$ răng)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (z1, z2)

    noidungcauhoi = ('Trong một cơ cấu truyền động của máy, hai bánh răng ăn khớp với nhau. Bánh răng thứ nhất có $%s$ răng, bánh răng thứ hai có $%s$ răng. Trong cùng một khoảng thời gian, số vòng quay của mỗi bánh răng và số răng của nó là hai đại lượng tỉ lệ nghịch.\n' % (z1, z2) + hinh_ve)

    # Ý a
    nb_da_1_d = '\\True Nếu bánh răng thứ nhất quay được $%s$ vòng thì tổng số răng đi qua điểm ăn khớp là $%s$ răng' % (v1_a, tong_rang)
    nb_da_1_s = 'Nếu bánh răng thứ nhất quay được $%s$ vòng thì tổng số răng đi qua điểm ăn khớp là $%s$ răng' % (v1_a, z2 * v1_a)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Mỗi vòng quay của bánh răng thứ nhất có $%s$ răng đi qua điểm ăn khớp, nên sau $%s$ vòng có $%s \\cdot %s = %s$ răng đi qua.' % (z1, v1_a, z1, v1_a, tong_rang))
    list_nb_2 = [loigiai_nb_1]

    # Ý b
    th_da_1_d = '\\True Tỉ số giữa số vòng quay của bánh răng thứ nhất và số vòng quay của bánh răng thứ hai trong cùng một thời gian là $%s$' % fmt_vn(ts_v1_v2)
    th_da_1_s = 'Tỉ số giữa số vòng quay của bánh răng thứ nhất và số vòng quay của bánh răng thứ hai trong cùng một thời gian là $%s$' % fmt_vn(ts_sai)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('Vì số vòng quay và số răng là hai đại lượng tỉ lệ nghịch nên $\\dfrac{n_1}{n_2} = \\dfrac{z_2}{z_1} = \\dfrac{%s}{%s} = %s$.' % (z2, z1, fmt_vn(ts_v1_v2)))
    list_th_2 = [loigiai_th_1]

    # Ý c
    vd_da_1_d = '\\True Khi bánh răng thứ nhất quay được $%s$ vòng thì bánh răng thứ hai quay được $%s$ vòng' % (v1_c, v2_c)
    vd_da_1_s = 'Khi bánh răng thứ nhất quay được $%s$ vòng thì bánh răng thứ hai quay được $%s$ vòng' % (v1_c, v1_c)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('Gọi $n_2$ là số vòng quay của bánh răng thứ hai. Ta có $%s \\cdot %s = %s \\cdot n_2 \\Rightarrow n_2 = \\dfrac{%s \\cdot %s}{%s} = %s$ (vòng).' % (z1, v1_c, z2, z1, v1_c, z2, v2_c))
    list_vd_2 = [loigiai_vd_1]

    # Ý d
    vdc_da_1_d = '\\True Để bánh răng thứ hai quay được $%s$ vòng thì bánh răng thứ nhất phải quay $%s$ vòng' % (v2_d, v1_d)
    vdc_da_1_s = 'Để bánh răng thứ hai quay được $%s$ vòng thì bánh răng thứ nhất phải quay $%s$ vòng' % (v2_d, v1_d + 5)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('Gọi $n_1$ là số vòng quay của bánh răng thứ nhất. Ta có $%s \\cdot n_1 = %s \\cdot %s \\Rightarrow n_1 = \\dfrac{%s \\cdot %s}{%s} = %s$ (vòng).' % (z1, z2, v2_d, z2, v2_d, z1, v1_d))
    list_vdc_2 = [loigiai_vdc_1]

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
