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


def fmt_frac(f):
    if f.denominator == 1:
        return str(f.numerator)
    return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)


def fmt_dec(val, digits=2):
    d = Decimal(str(val)).quantize(Decimal('1.' + '0'*digits) if digits > 0 else Decimal('1'), rounding=ROUND_HALF_UP)
    s = str(d).rstrip('0').rstrip('.') if digits > 0 else str(d)
    if s == '-0':
        s = '0'
    return s.replace('.', ',')


def bt_dang3_p2_b2_c8_ds8(self):
    # Dạng 3: Rút thẻ số trong một khoảng cho trước – Kết hợp ước số và bội số
    start_num = random.choice([11, 21, 31])
    tong = random.choice([15, 20, 25])
    end_num = start_num + tong - 1
    nums = list(range(start_num, end_num + 1))

    tikz_hinh = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (1.3,1.8);\n'
        '\\node at (0.65,0.9) {$%s$};\n'
        '\\draw[line width=1pt] (1.8,0) rectangle (3.1,1.8);\n'
        '\\node at (2.45,0.9) {$%s$};\n'
        '\\node at (3.8,0.9) {$\\dots$};\n'
        '\\draw[line width=1pt] (4.5,0) rectangle (5.8,1.8);\n'
        '\\node at (5.15,0.9) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (start_num, start_num + 1, end_num)

    noidungcauhoi = (
        'Một hộp chứa các tấm thẻ giống hệt nhau được đánh số liên tiếp từ $%s$ đến $%s$. Rút ngẫu nhiên một tấm thẻ từ hộp. Xét tính đúng, sai của các khẳng định sau: %s'
        % (start_num, end_num, tikz_hinh)
    )

    nb_da_1_d = '\\True Tổng số kết quả có thể của hành động rút thẻ là $%s$' % (tong)
    nb_da_1_s = 'Tổng số kết quả có thể của hành động rút thẻ là $%s$' % (end_num - start_num)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = 'Số tấm thẻ trong hộp là $%s - %s + 1 = %s$ (tấm thẻ). Do đó có $%s$ kết quả có thể và các kết quả này là đồng khả năng.' % (end_num, start_num, tong, tong)
    list_nb_2 = [loigiai_nb_1]

    boi5 = [x for x in nums if x % 5 == 0]
    p_boi5 = Fraction(len(boi5), tong)
    p_boi5_sai = Fraction(len(boi5) + 1, tong)
    th_da_1_d = '\\True Xác suất để rút được thẻ ghi số là bội của $5$ bằng $%s$' % (fmt_frac(p_boi5))
    th_da_1_s = 'Xác suất để rút được thẻ ghi số là bội của $5$ bằng $%s$' % (fmt_frac(p_boi5_sai))
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = 'Các số là bội của $5$ từ $%s$ đến $%s$ là: $%s$ (gồm $%s$ số). \\\\ Vậy xác suất rút được thẻ ghi số là bội của $5$ là $\\dfrac{%s}{%s} = %s$.' % (start_num, end_num, '; '.join(str(x) for x in boi5), len(boi5), len(boi5), tong, fmt_frac(p_boi5))
    list_th_2 = [loigiai_th_1]

    uoc60 = [x for x in nums if 60 % x == 0]
    p_uoc60 = Fraction(len(uoc60), tong)
    p_uoc60_sai = Fraction(len(uoc60) + 1, tong)
    vd_da_1_d = '\\True Xác suất để rút được thẻ ghi số là ước của $60$ bằng $%s$' % (fmt_frac(p_uoc60))
    vd_da_1_s = 'Xác suất để rút được thẻ ghi số là ước của $60$ bằng $%s$' % (fmt_frac(p_uoc60_sai))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = 'Các ước dương của $60$ nằm trong khoảng từ $%s$ đến $%s$ là: $%s$ (gồm $%s$ số). \\\\ Vậy xác suất rút được thẻ ghi số là ước của $60$ là $\\dfrac{%s}{%s} = %s$.' % (start_num, end_num, '; '.join(str(x) for x in uoc60), len(uoc60), len(uoc60), tong, fmt_frac(p_uoc60))
    list_vd_2 = [loigiai_vd_1]

    giong_nhau = [x for x in nums if x % 11 == 0]
    p_gn = Fraction(len(giong_nhau), tong)
    p_gn_sai = Fraction(1, tong) if len(giong_nhau) != 1 else Fraction(2, tong)
    vdc_da_1_d = '\\True Xác suất để rút được thẻ ghi số có hai chữ số giống nhau bằng $%s$' % (fmt_frac(p_gn))
    vdc_da_1_s = 'Xác suất để rút được thẻ ghi số có hai chữ số giống nhau bằng $%s$' % (fmt_frac(p_gn_sai))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = 'Các số có hai chữ số giống nhau từ $%s$ đến $%s$ là: $%s$ (gồm $%s$ số). \\\\ Vậy xác suất cần tìm là $\\dfrac{%s}{%s} = %s$.' % (start_num, end_num, '; '.join(str(x) for x in giong_nhau), len(giong_nhau), len(giong_nhau), tong, fmt_frac(p_gn))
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
