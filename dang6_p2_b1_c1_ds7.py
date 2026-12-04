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

def fmt_vn(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.numerator < 0:
            return "-\\dfrac{%d}{%d}" % (abs(val.numerator), val.denominator)
        return "\\dfrac{%d}{%d}" % (val.numerator, val.denominator)
    s = str(val)
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
        s = s.replace('.', ',')
    return s

def fmt_dec(val_dec):
    s = format(val_dec, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
        s = s.replace('.', ',')
    return s

def bt_dang6_p2_b1_c1_ds7(self):
    # Dạng 6: Đọc tọa độ điểm trên trục số với cách chia đơn vị không chuẩn
    step_m = random.choice([2, 3, 4])
    step_n = random.choice([1, 2, 3])
    val_m = Fraction(-2 * step_m, 10)
    val_n = Fraction(10 + 2 * step_n, 10)
    dist_mn = val_n - val_m

    x_m = -step_m * 0.4
    x_n = 2.0 + step_n * 0.4

    noidungcauhoi = (
        '''Trên trục số nằm ngang như hình vẽ dưới đây, đoạn thẳng từ điểm $-1$ đến điểm $1$ được chia thành $10$ phần bằng nhau. Điểm $M$ nằm bên trái gốc $O$ và cách $O$ một đoạn bằng $%d$ phần chia đó; điểm $N$ nằm bên phải điểm $1$ và cách điểm $1$ một đoạn bằng $%d$ phần chia đó.\\
        \\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\draw[line width=1pt, ->] (-3.2,0) -- (4.2,0);
        \\foreach \\x in {-2.0,-1.6,-1.2,-0.8,-0.4,0,0.4,0.8,1.2,1.6,2.0,2.4,2.8,3.2,3.6}
            \\draw[line width=1pt] (\\x,-0.08) -- (\\x,0.08);
        \\fill (-2.0,0) circle (1pt) node[below=3pt] {$-1$};
        \\fill (0,0) circle (1pt) node[below=3pt] {$0$};
        \\fill (2.0,0) circle (1pt) node[below=3pt] {$1$};
        \\fill (%.1f,0) circle (1pt) node[above=3pt] {$M$};
        \\fill (%.1f,0) circle (1pt) node[above=3pt] {$N$};
        \\end{tikzpicture}
        \\end{center}'''
        % (step_m, step_n, x_m, x_n)
    )

    nb_da_1_d = '\\True Mỗi phần chia nhỏ trên trục số có độ dài bằng $0,2$ đơn vị'
    nb_da_1_s = 'Mỗi phần chia nhỏ trên trục số có độ dài bằng $0,1$ đơn vị'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        '''Đoạn thẳng từ điểm $-1$ đến điểm $1$ có độ dài là $1 - (-1) = 2$ đơn vị. Chia đoạn đó thành $10$ phần bằng nhau thì mỗi phần chia có độ dài là $\\dfrac{2}{10} = 0,2$ đơn vị.'''
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Điểm $M$ biểu diễn số hữu tỉ $%s$' % fmt_vn(val_m)
    th_da_1_s = 'Điểm $M$ biểu diễn số hữu tỉ $-\\dfrac{%d}{10}$' % step_m
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        '''Điểm $M$ nằm bên trái gốc $O$ và cách $O$ một đoạn bằng $%d \\cdot 0,2 = %s$ đơn vị nên điểm $M$ biểu diễn số hữu tỉ $-%s = %s$.'''
        % (step_m, fmt_dec(Decimal(2 * step_m) / Decimal(10)), fmt_dec(Decimal(2 * step_m) / Decimal(10)), fmt_vn(val_m))
    )
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Điểm $N$ biểu diễn số hữu tỉ $%s$' % fmt_dec(Decimal(val_n.numerator) / Decimal(val_n.denominator))
    vd_da_1_s = 'Điểm $N$ biểu diễn số hữu tỉ $%s$' % fmt_dec(Decimal(10 + step_n) / Decimal(10))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        '''Điểm $N$ nằm bên phải điểm $1$ và cách điểm $1$ một đoạn bằng $%d \\cdot 0,2 = %s$ đơn vị nên $N$ biểu diễn số $1 + %s = %s$.'''
        % (step_n, fmt_dec(Decimal(2 * step_n) / Decimal(10)), fmt_dec(Decimal(2 * step_n) / Decimal(10)), fmt_dec(Decimal(val_n.numerator) / Decimal(val_n.denominator)))
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Khoảng cách từ điểm $M$ đến điểm $N$ trên trục số bằng $%s$ đơn vị' % fmt_dec(Decimal(dist_mn.numerator) / Decimal(dist_mn.denominator))
    vdc_da_1_s = 'Khoảng cách từ điểm $M$ đến điểm $N$ trên trục số bằng $%s$ đơn vị' % fmt_dec(Decimal((val_n + val_m).numerator) / Decimal((val_n + val_m).denominator))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        '''Từ điểm $M$ đến gốc $O$ có $%d$ phần chia, từ gốc $O$ đến điểm $N$ có $5 + %d = %d$ phần chia. Tổng cộng đoạn $MN$ gồm $%d$ phần chia, ứng với độ dài $%d \\cdot 0,2 = %s$ đơn vị.'''
        % (step_m, step_n, 5 + step_n, step_m + 5 + step_n, step_m + 5 + step_n, fmt_dec(Decimal(dist_mn.numerator) / Decimal(dist_mn.denominator)))
    )
    list_vdc_2 = [loigiai_vdc_1]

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

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\choiceTFn\n' +
               '{' + str(shuffled_answers_nb[0]) + '}\n' +
               '{' + str(shuffled_answers_th[0]) + '}\n' +
               '{' + str(shuffled_answers_vd[0]) + '}\n' +
               '{' + str(shuffled_answers_vdc[0]) + '}\n' +
               '\\loigiai{\n' +
               '\\begin{enumEX}[a)]{1}\n' +
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}}\n' +
               '\\end{ex}\n' +
               '\\end{minipage}\n\n')
    return content
