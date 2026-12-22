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

def bt_dang18_p2_b1_c1_ds7(self):
    # Dạng 18: Ứng dụng đánh giá thành tích thể thao (điền kinh)
    record_str = random.choice(['10,20', '10,40', '10,50', '10,60', '10,80'])
    cuong_frac = random.choice([
        Fraction(-3, 20), Fraction(-1, 5), Fraction(-1, 4), Fraction(-7, 20), Fraction(-2, 5)
    ])
    cuong_dec = Decimal(cuong_frac.numerator) / Decimal(cuong_frac.denominator)
    an_dec = cuong_dec + Decimal(random.choice(['0.03', '0.04', '0.05', '0.07', '0.08']))

    binh_frac = random.choice([
        Fraction(1, 5), Fraction(1, 4), Fraction(3, 10), Fraction(7, 20), Fraction(2, 5)
    ])
    binh_dec = Decimal(binh_frac.numerator) / Decimal(binh_frac.denominator)
    dung_dec = binh_dec - Decimal(random.choice(['0.03', '0.04', '0.05', '0.06']))

    noidungcauhoi = (
        '''Trong một cuộc thi chạy cự li $100\\text{ m}$, thành tích chênh lệch so với kỉ lục giải đấu ($%s\\text{ giây}$) của bốn vận động viên được ghi nhận bằng số hữu tỉ (số âm biểu thị chạy nhanh hơn kỉ lục, số dương biểu thị chạy chậm hơn kỉ lục):\\\\
        \\begin{center}
        \\begin{tabular}{|l|c|c|c|c|}
        \\hline
        Vận động viên & An & Bình & Cường & Dũng \\\\
        \\hline
        Chênh lệch (giây) & $%s$ & $+%s$ & $%s$ & $+%s$ \\\\
        \\hline
        \\end{tabular}
        \\end{center}'''
        % (record_str, fmt_dec(an_dec), fmt_vn(binh_frac), fmt_vn(cuong_frac), fmt_dec(dung_dec))
    )

    nb_da_1_d = '\\True Có đúng hai vận động viên đã phá được kỉ lục của giải đấu'
    nb_da_1_s = 'Có ba vận động viên đã phá được kỉ lục của giải đấu'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        '''Các vận động viên phá kỉ lục có mức chênh lệch là số âm (chạy ít thời gian hơn kỉ lục), gồm An ($%s\\text{ giây}$) và Cường ($%s = %s\\text{ giây}$). Vậy có $2$ vận động viên.'''
        % (fmt_dec(an_dec), fmt_vn(cuong_frac), fmt_dec(cuong_dec))
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Vận động viên Cường chạy nhanh hơn vận động viên An'
    th_da_1_s = 'Vận động viên An chạy nhanh hơn vận động viên Cường'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        '''Ta có $%s = %s < %s$, nghĩa là Cường ít thời gian hơn kỉ lục $%s\\text{ giây}$ trong khi An ít hơn $%s\\text{ giây}$, nên Cường chạy nhanh hơn An.'''
        % (fmt_vn(cuong_frac), fmt_dec(cuong_dec), fmt_dec(an_dec), fmt_dec(-cuong_dec), fmt_dec(-an_dec))
    )
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Vận động viên Dũng về đích sớm hơn vận động viên Bình'
    vd_da_1_s = 'Vận động viên Bình về đích sớm hơn vận động viên Dũng'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        '''Ta có $+%s = +%s > +%s$, nên Dũng chậm hơn kỉ lục ít thời gian hơn Bình, suy ra Dũng về đích sớm hơn Bình.'''
        % (fmt_vn(binh_frac), fmt_dec(binh_dec), fmt_dec(dung_dec))
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Người giành huy chương Vàng (thời gian chạy ít nhất) là vận động viên Cường'
    vdc_da_1_s = 'Người giành huy chương Vàng (thời gian chạy ít nhất) là vận động viên An'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        '''So sánh mức chênh lệch: $%s < %s < +%s < +%s$, nên Cường có thời gian chạy ít nhất và giành huy chương Vàng.'''
        % (fmt_dec(cuong_dec), fmt_dec(an_dec), fmt_dec(dung_dec), fmt_dec(binh_dec))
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
