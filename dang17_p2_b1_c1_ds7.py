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

def bt_dang17_p2_b1_c1_ds7(self):
    # Dạng 17: Ứng dụng đo độ sâu mực nước của thiết bị lặn
    while True:
        d3_frac = random.choice([
            Fraction(-9, 10), Fraction(-19, 20), Fraction(-11, 10),
            Fraction(-6, 5), Fraction(-13, 10), Fraction(-7, 5), Fraction(-3, 2)
        ])
        d2_frac = random.choice([
            Fraction(-4, 5), Fraction(-3, 4), Fraction(-7, 10),
            Fraction(-3, 5), Fraction(-1, 2), Fraction(-2, 5)
        ])
        d3_dec = Decimal(d3_frac.numerator) / Decimal(d3_frac.denominator)
        d2_dec = Decimal(d2_frac.numerator) / Decimal(d2_frac.denominator)
        if d2_dec - d3_dec >= Decimal('0.10'):
            break

    d1_dec = d3_dec + Decimal('0.05')
    if d2_dec - d3_dec >= Decimal('0.20'):
        d1_dec = random.choice([d3_dec + Decimal('0.05'), d2_dec - Decimal('0.05')])
    d4_dec = d2_dec + Decimal(random.choice(['0.05', '0.08', '0.10', '0.12', '0.15']))
    if d4_dec >= 0:
        d4_dec = d2_dec / Decimal('2')

    depth2_m = int(-d2_dec * 1000)
    wrong_depth2_m = depth2_m - random.choice([150, 200, 250, 350])

    noidungcauhoi = (
        '''Bốn thiết bị lặn tự hành đang khảo sát đáy biển ở các độ cao so với mực nước biển (lấy mực nước biển là mốc $0\\text{ km}$) được thống kê trong bảng sau:\\\\
        \\begin{center}
        \\begin{tabular}{|l|c|c|c|c|}
        \\hline
        Thiết bị & Thiết bị 1 & Thiết bị 2 & Thiết bị 3 & Thiết bị 4 \\\\
        \\hline
        Độ cao ($\\text{km}$) & $%s$ & $%s$ & $%s$ & $%s$ \\\\
        \\hline
        \\end{tabular}
        \\end{center}'''
        % (fmt_dec(d1_dec), fmt_vn(d2_frac), fmt_vn(d3_frac), fmt_dec(d4_dec))
    )

    nb_da_1_d = '\\True Thiết bị 2 đang ở độ sâu $%d\\text{ m}$ dưới mực nước biển' % depth2_m
    nb_da_1_s = 'Thiết bị 2 đang ở độ sâu $%d\\text{ m}$ dưới mực nước biển' % wrong_depth2_m
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        '''Ta có $%s\\text{ km} = %s\\text{ km} = -%d\\text{ m}$, nên Thiết bị 2 đang ở độ sâu $%d\\text{ m}$ dưới mực nước biển.'''
        % (fmt_vn(d2_frac), fmt_dec(d2_dec), depth2_m, depth2_m)
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Thiết bị 4 đang ở vị trí nông hơn (gần mặt biển hơn) Thiết bị 1'
    th_da_1_s = 'Thiết bị 4 đang lặn sâu hơn Thiết bị 1'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        '''Vì $%s > %s$ nên Thiết bị 4 có độ cao lớn hơn Thiết bị 1, tức là ở gần mặt biển hơn Thiết bị 1.'''
        % (fmt_dec(d4_dec), fmt_dec(d1_dec))
    )
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Thiết bị 3 là thiết bị đang ở vị trí sâu nhất trong bốn thiết bị'
    vd_da_1_s = 'Thiết bị 1 là thiết bị đang ở vị trí sâu nhất trong bốn thiết bị'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        '''Ta có $%s = %s < %s < %s < %s$, nên Thiết bị 3 có độ cao thấp nhất, tức là đang ở vị trí sâu nhất.'''
        % (fmt_vn(d3_frac), fmt_dec(d3_dec), fmt_dec(d1_dec), fmt_dec(d2_dec), fmt_dec(d4_dec))
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Thứ tự các thiết bị từ vị trí nông nhất đến sâu nhất là: Thiết bị 4, Thiết bị 2, Thiết bị 1, Thiết bị 3'
    vdc_da_1_s = 'Thứ tự các thiết bị từ vị trí nông nhất đến sâu nhất là: Thiết bị 4, Thiết bị 1, Thiết bị 2, Thiết bị 3'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        '''Vì $%s > %s > %s > %s$ nên thứ tự từ vị trí nông nhất đến sâu nhất là: Thiết bị 4, Thiết bị 2, Thiết bị 1, Thiết bị 3.'''
        % (fmt_dec(d4_dec), fmt_dec(d2_dec), fmt_dec(d1_dec), fmt_dec(d3_dec))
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
